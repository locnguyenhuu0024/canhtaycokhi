"""Pure nominal geometry and forward-drive kinematics for fixed-ring planetary stages."""

from dataclasses import dataclass, replace
from math import cos, isfinite, pi, radians, sin, sqrt, tau
from typing import Literal

MAX_PLANET_COUNT = 100


class InputError(ValueError):
    """Identify the configuration field that failed validation."""

    def __init__(self, field: str, message: str) -> None:
        super().__init__(f"{field}: {message}")
        self.field = field


def _integer(field: str, value: int, maximum: int) -> None:
    if type(value) is not int or not 1 <= value <= maximum:
        raise InputError(field, f"expected an integer from 1 to {maximum}")


def _real(field: str, value: float, lower: float, upper: float) -> None:
    if type(value) not in (int, float) or not lower <= value <= upper:
        raise InputError(field, f"expected a finite number from {lower} to {upper}")


@dataclass(frozen=True)
class Stage:
    """Standard unshifted spur gears, with a common module in mm and angle in rad."""

    sun_teeth: int = 18
    planet_teeth: int = 27
    ring_teeth: int = 72
    module_mm: float = 1.0
    planet_count: int = 3
    pressure_angle_rad: float = radians(20)

    def __post_init__(self) -> None:
        for field in ("sun_teeth", "planet_teeth", "ring_teeth"):
            _integer(field, getattr(self, field), 10_000)
        _integer("planet_count", self.planet_count, MAX_PLANET_COUNT)
        _real("module_mm", self.module_mm, 1e-6, 1e4)
        _real("pressure_angle_rad", self.pressure_angle_rad, 0, pi / 2)
        if not 0 < self.pressure_angle_rad < pi / 2:
            raise InputError("pressure_angle_rad", "expected an angle strictly between 0 and π/2")


@dataclass(frozen=True)
class OperatingPoint:
    """Signed input speed in rpm, torque magnitude in N·m, forward efficiency per stage."""

    input_rpm: float = 300.0
    input_torque_nm: float = 0.2
    efficiency: float = 0.9
    stages: int = 1

    def __post_init__(self) -> None:
        _real("input_rpm", self.input_rpm, -1e9, 1e9)
        _real("input_torque_nm", self.input_torque_nm, 0, 1e9)
        _real("efficiency", self.efficiency, 0, 1)
        if self.efficiency == 0:
            raise InputError("efficiency", "expected strictly positive efficiency")
        _integer("stages", self.stages, 12)


@dataclass(frozen=True)
class Circles:
    pitch_radius_mm: float
    base_radius_mm: float
    addendum_radius_mm: float
    root_radius_mm: float


@dataclass(frozen=True)
class Diagnostic:
    severity: Literal["error", "review"]
    code: str


@dataclass(frozen=True)
class Geometry:
    sun: Circles
    planet: Circles
    ring: Circles
    center_distance_mm: float
    required_ring_teeth: int
    phase_remainder: int
    adjacent_axis_distance_mm: float | None
    planet_clearance_mm: float | None
    diagnostics: tuple[Diagnostic, ...]
    usable: bool


@dataclass(frozen=True)
class AngularRates:
    """Absolute angular velocities in rad/s, positive counterclockwise."""

    sun: float
    planet: float
    ring: float
    carrier: float


@dataclass(frozen=True)
class Performance:
    stage_ratio: float
    total_ratio: float
    total_efficiency: float
    output_rpm: float
    ideal_output_torque_nm: float
    estimated_output_torque_nm: float
    input_power_w: float
    output_power_w: float
    first_stage_rates_rad_s: AngularRates


def _circles(teeth: int, stage: Stage, *, internal: bool = False) -> Circles:
    pitch = stage.module_mm * teeth / 2
    direction = -1 if internal else 1
    return Circles(
        pitch, pitch * cos(stage.pressure_angle_rad),
        pitch + direction * stage.module_mm,
        pitch - direction * 1.25 * stage.module_mm,
    )


def geometry(stage: Stage) -> Geometry:
    """Check nominal coaxial geometry and conservative planet tip-circle clearance."""
    sun = _circles(stage.sun_teeth, stage)
    planet = _circles(stage.planet_teeth, stage)
    ring = _circles(stage.ring_teeth, stage, internal=True)
    required_ring = stage.sun_teeth + 2 * stage.planet_teeth
    center = sun.pitch_radius_mm + planet.pitch_radius_mm
    remainder = (stage.sun_teeth + stage.ring_teeth) % stage.planet_count
    chord = clearance = None
    diagnostics = []
    if stage.ring_teeth != required_ring:
        diagnostics.append(Diagnostic("error", "ring_relation"))
    if remainder:
        diagnostics.append(Diagnostic("error", "equal_spacing_phase"))
    if min(sun.root_radius_mm, planet.root_radius_mm, ring.addendum_radius_mm) <= 0:
        diagnostics.append(Diagnostic("error", "nonpositive_radius"))
    if stage.planet_count > 1:
        chord = 2 * center * sin(pi / stage.planet_count)
        tip_diameter = 2 * planet.addendum_radius_mm
        clearance = chord - tip_diameter
        if clearance <= 1e-12 * max(chord, tip_diameter):
            diagnostics.append(Diagnostic("error", "tip_envelopes"))
    diagnostics.append(Diagnostic("review", "mechanical_review"))
    return Geometry(sun, planet, ring, center, required_ring, remainder, chord, clearance,
                    tuple(diagnostics), all(item.severity != "error" for item in diagnostics))


def suggest_planet_count(stage: Stage, layout: Geometry) -> int | None:
    """Find the closest usable planet count when spacing is the only problem."""
    errors = {item.code for item in layout.diagnostics if item.severity == "error"}
    if not errors or errors - {"equal_spacing_phase", "tip_envelopes"}:
        return None
    counts = sorted(range(1, MAX_PLANET_COUNT + 1), key=lambda count: abs(count - stage.planet_count))
    for count in counts:
        if count != stage.planet_count and geometry(replace(stage, planet_count=count)).usable:
            return count
    return None


def angular_rates(stage: Stage, sun_rad_s: float, ring_rad_s: float = 0.0) -> AngularRates:
    """Solve Willis and the external sun–planet mesh in the carrier frame."""
    if stage.ring_teeth != stage.sun_teeth + 2 * stage.planet_teeth:
        raise InputError("ring_teeth", "nominal coaxial geometry is required")
    _real("sun_rad_s", sun_rad_s, -1e12, 1e12)
    _real("ring_rad_s", ring_rad_s, -1e12, 1e12)
    tooth_sum = stage.sun_teeth + stage.ring_teeth
    carrier = (sun_rad_s * stage.sun_teeth + ring_rad_s * stage.ring_teeth) / tooth_sum
    planet = carrier - (sun_rad_s - carrier) * stage.sun_teeth / stage.planet_teeth
    return AngularRates(sun_rad_s, planet, ring_rad_s, carrier)


def _performance(stage: Stage, point: OperatingPoint) -> Performance:
    stage_ratio = 1 + stage.ring_teeth / stage.sun_teeth
    total_ratio = stage_ratio ** point.stages
    efficiency = point.efficiency ** point.stages
    output_rpm = point.input_rpm / total_ratio
    ideal_torque = point.input_torque_nm * total_ratio
    sun_rate = point.input_rpm * tau / 60
    input_power = point.input_torque_nm * abs(sun_rate)
    return Performance(
        stage_ratio, total_ratio, efficiency, output_rpm, ideal_torque,
        efficiency * ideal_torque, input_power, efficiency * input_power,
        angular_rates(stage, sun_rate),
    )


def evaluate(stage: Stage, point: OperatingPoint) -> tuple[Geometry, Performance | None]:
    """Return nominal checks and suppress performance when a geometry check fails."""
    layout = geometry(stage)
    return layout, _performance(stage, point) if layout.usable else None


def involute_point(base_radius_mm: float, t: float) -> tuple[float, float]:
    """An external involute from the base circle, with dimensionless t ≥ 0."""
    if not isfinite(base_radius_mm) or base_radius_mm <= 0 or not isfinite(t) or t < 0:
        raise ValueError("expected a positive finite radius and nonnegative finite t")
    return (base_radius_mm * (cos(t) + t * sin(t)),
            base_radius_mm * (sin(t) - t * cos(t)))


def sun_involute(circles: Circles, samples: int = 121) -> list[tuple[float, float]]:
    """Sample the geometric involute from base radius to nominal tip radius."""
    if type(samples) is not int or samples < 2:
        raise ValueError("at least two samples are required")
    ratio = circles.addendum_radius_mm / circles.base_radius_mm
    end = sqrt((ratio - 1) * (ratio + 1))
    return [involute_point(circles.base_radius_mm, end * index / (samples - 1))
            for index in range(samples)]
