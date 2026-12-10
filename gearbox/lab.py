"""Map the local Lab input and export schema to the pure gearbox engine."""

from dataclasses import asdict
from math import degrees, radians

from .model import InputError, OperatingPoint, Stage, _real, evaluate, suggest_planet_count, sun_involute


def example_configuration() -> dict:
    stage = Stage()
    config = asdict(stage)
    config["pressure_angle_deg"] = degrees(config.pop("pressure_angle_rad"))
    return {**config, **asdict(OperatingPoint())}


def analyze(config: dict) -> dict:
    """Generate a JSON-compatible calculation record with explicit units in field names."""
    expected = set(example_configuration())
    if not isinstance(config, dict) or config.keys() != expected:
        raise InputError("configuration", "configuration fields do not match schema version 1")
    _real("pressure_angle_deg", config["pressure_angle_deg"], 0, 90)
    angle = config["pressure_angle_deg"]
    if not 0 < angle < 90:
        raise InputError("pressure_angle_deg", "expected an angle strictly between 0 and 90 degrees")
    stage = Stage(config["sun_teeth"], config["planet_teeth"], config["ring_teeth"],
                  config["module_mm"], config["planet_count"], radians(angle))
    point = OperatingPoint(config["input_rpm"], config["input_torque_nm"],
                           config["efficiency"], config["stages"])
    layout, performance = evaluate(stage, point)
    return {
        "schema_version": 1,
        "data_class": "simulated",
        "model": "identical_unshifted_spur_stages_sun_input_fixed_ring_carrier_output",
        "configuration": dict(config),
        "geometry": asdict(layout),
        "suggested_planet_count": suggest_planet_count(stage, layout),
        "performance": asdict(performance) if performance is not None else None,
        "sun_involute_xy_mm": sun_involute(layout.sun),
    }
