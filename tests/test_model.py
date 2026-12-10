import unittest
from math import hypot, nextafter, pi, radians, sin, tau

from gearbox.lab import analyze, example_configuration
from gearbox.model import InputError, OperatingPoint, Stage, angular_rates, evaluate, geometry, sun_involute


class GeometryTests(unittest.TestCase):
    def test_example_circles_and_clearance(self):
        layout = geometry(Stage())
        self.assertTrue(layout.usable)
        self.assertEqual(layout.required_ring_teeth, 72)
        self.assertEqual(layout.phase_remainder, 0)
        self.assertAlmostEqual(layout.center_distance_mm, 22.5)
        self.assertAlmostEqual(2 * layout.ring.pitch_radius_mm, 72)
        self.assertAlmostEqual(2 * layout.ring.addendum_radius_mm, 70)
        self.assertAlmostEqual(2 * layout.ring.root_radius_mm, 74.5)
        self.assertAlmostEqual(layout.adjacent_axis_distance_mm, 45 * sin(pi / 3))
        self.assertAlmostEqual(layout.planet_clearance_mm, 9.97114317)
        self.assertEqual([item.severity for item in layout.diagnostics], ["review"])

    def test_geometry_errors_suppress_performance(self):
        for stage, issue in (
            (Stage(ring_teeth=74), "ring_relation"),
            (Stage(planet_count=4), "equal_spacing_phase"),
            (Stage(planet_count=6), "tip_envelopes"),
            (Stage(sun_teeth=2, planet_teeth=5, ring_teeth=12, planet_count=1), "nonpositive_radius"),
        ):
            with self.subTest(stage=stage):
                layout, performance = evaluate(stage, OperatingPoint())
                self.assertFalse(layout.usable)
                self.assertIn(issue, [item.code for item in layout.diagnostics if item.severity == "error"])
                self.assertIsNone(performance)

    def test_clearance_has_contact_boundary(self):
        # At N=6 the chord equals a, so Zs = Zp + 4 gives nominal contact.
        touching = geometry(Stage(sun_teeth=28, planet_teeth=24, ring_teeth=76, planet_count=6))
        self.assertAlmostEqual(touching.planet_clearance_mm, 0)
        self.assertIn("tip_envelopes", [item.code for item in touching.diagnostics])

    def test_single_planet_has_no_adjacent_pair(self):
        layout = geometry(Stage(planet_count=1))
        self.assertTrue(layout.usable)
        self.assertIsNone(layout.adjacent_axis_distance_mm)
        self.assertIsNone(layout.planet_clearance_mm)

    def test_module_rescales_geometry_but_not_kinematics(self):
        baseline, base_performance = evaluate(Stage(), OperatingPoint())
        scaled, performance = evaluate(Stage(module_mm=0.75), OperatingPoint())
        self.assertAlmostEqual(scaled.planet_clearance_mm, 0.75 * baseline.planet_clearance_mm)
        self.assertEqual(performance, base_performance)

    def test_involute_starts_at_base_and_ends_at_tip(self):
        for angle in (radians(14.5), radians(20), radians(25), nextafter(pi / 2, 0)):
            with self.subTest(angle=angle):
                sun = geometry(Stage(pressure_angle_rad=angle)).sun
                points = sun_involute(sun)
                radii = [hypot(x, y) for x, y in points]
                self.assertEqual(points[0], (sun.base_radius_mm, 0))
                self.assertAlmostEqual(radii[-1], sun.addendum_radius_mm)
                self.assertTrue(all(a < b for a, b in zip(radii, radii[1:])))


class PerformanceTests(unittest.TestCase):
    def test_one_stage_example_and_power_balance(self):
        _, result = evaluate(Stage(), OperatingPoint())
        self.assertAlmostEqual(result.stage_ratio, 5)
        self.assertAlmostEqual(result.total_ratio, 5)
        self.assertAlmostEqual(result.total_efficiency, 0.9)
        self.assertAlmostEqual(result.output_rpm, 60)
        self.assertAlmostEqual(result.ideal_output_torque_nm, 1)
        self.assertAlmostEqual(result.estimated_output_torque_nm, 0.9)
        self.assertAlmostEqual(result.input_power_w, tau)
        self.assertAlmostEqual(result.output_power_w, 0.9 * tau)
        self.assertAlmostEqual(result.output_power_w, result.estimated_output_torque_nm * 60 * tau / 60)

    def test_two_stage_example(self):
        _, result = evaluate(Stage(), OperatingPoint(stages=2))
        self.assertAlmostEqual(result.total_ratio, 25)
        self.assertAlmostEqual(result.total_efficiency, 0.81)
        self.assertAlmostEqual(result.output_rpm, 12)
        self.assertAlmostEqual(result.estimated_output_torque_nm, 4.05)
        self.assertAlmostEqual(result.output_power_w, result.estimated_output_torque_nm * 12 * tau / 60)

    def test_willis_and_both_meshes_for_both_directions_and_rest(self):
        stage = Stage()
        for sun in (300 * tau / 60, -300 * tau / 60, 0):
            for ring in (0, 0.8, sun):
                with self.subTest(sun=sun, ring=ring):
                    rates = angular_rates(stage, sun, ring)
                    external = (rates.sun - rates.carrier) * stage.sun_teeth
                    planet = (rates.planet - rates.carrier) * stage.planet_teeth
                    internal = (rates.ring - rates.carrier) * stage.ring_teeth
                    self.assertAlmostEqual(external + internal, 0)
                    self.assertAlmostEqual(external + planet, 0)
                    self.assertAlmostEqual(planet - internal, 0)
                    if ring == 0:
                        self.assertAlmostEqual(rates.carrier, sun / 5)
                        self.assertAlmostEqual(rates.planet, -sun / 3)

    def test_negative_speed_and_zero_preserve_power_convention(self):
        for speed in (-300, 0):
            with self.subTest(speed=speed):
                _, result = evaluate(Stage(), OperatingPoint(input_rpm=speed))
                self.assertAlmostEqual(result.output_rpm, speed / 5)
                self.assertAlmostEqual(result.input_power_w, 0.2 * abs(speed) * tau / 60)
                self.assertAlmostEqual(result.estimated_output_torque_nm, 0.9)

    def test_zero_load_and_ideal_efficiency(self):
        _, zero = evaluate(Stage(), OperatingPoint(input_torque_nm=0))
        _, ideal = evaluate(Stage(), OperatingPoint(efficiency=1))
        self.assertEqual(zero.output_power_w, 0)
        self.assertEqual(zero.estimated_output_torque_nm, 0)
        self.assertAlmostEqual(ideal.input_power_w, ideal.output_power_w)


class InputTests(unittest.TestCase):
    def test_validation_rejects_invalid_typed_fields(self):
        for factory, field, value in (
            (Stage, "sun_teeth", True), (Stage, "planet_teeth", 0), (Stage, "ring_teeth", 72.25),
            (Stage, "module_mm", 0), (Stage, "module_mm", float("inf")), (Stage, "planet_count", 0),
            (Stage, "pressure_angle_rad", float("nan")), (Stage, "pressure_angle_rad", pi / 2),
            (OperatingPoint, "input_rpm", "-300"), (OperatingPoint, "input_torque_nm", -0.2),
            (OperatingPoint, "efficiency", 0), (OperatingPoint, "efficiency", 1.1),
            (OperatingPoint, "stages", 1.5),
        ):
            with self.subTest(field=field, value=value), self.assertRaises(InputError) as raised:
                factory(**{field: value})
            self.assertEqual(raised.exception.field, field)

    def test_export_schema_and_degree_conversion(self):
        record = analyze(example_configuration())
        self.assertEqual(record["data_class"], "simulated")
        self.assertEqual(record["schema_version"], 1)
        self.assertEqual(record["configuration"]["pressure_angle_deg"], 20)
        self.assertAlmostEqual(record["geometry"]["sun"]["base_radius_mm"], 8.457233587)
        self.assertAlmostEqual(record["performance"]["total_ratio"], 5)

    def test_export_reports_geometry_error_without_performance(self):
        record = analyze({**example_configuration(), "planet_count": 6})
        self.assertFalse(record["geometry"]["usable"])
        self.assertIsNone(record["performance"])
        self.assertEqual(record["suggested_planet_count"], 3)

    def test_sun_edit_keeps_planet_count_until_a_valid_suggestion_is_adopted(self):
        edited = {**example_configuration(), "sun_teeth": 19, "ring_teeth": 73}
        invalid = analyze(edited)
        self.assertEqual(invalid["configuration"]["planet_count"], 3)
        self.assertIsNone(invalid["performance"])
        self.assertEqual(invalid["geometry"]["phase_remainder"], 2)
        self.assertEqual(invalid["suggested_planet_count"], 2)
        corrected = analyze({**edited, "planet_count": invalid["suggested_planet_count"]})
        self.assertTrue(corrected["geometry"]["usable"])
        self.assertIsNone(corrected["suggested_planet_count"])
        self.assertAlmostEqual(corrected["performance"]["total_ratio"], 1 + 73 / 19)

    def test_planet_suggestion_does_not_mask_ring_geometry_error(self):
        wrong_ring = analyze({**example_configuration(), "sun_teeth": 19})
        self.assertEqual(wrong_ring["geometry"]["required_ring_teeth"], 73)
        self.assertIsNone(wrong_ring["suggested_planet_count"])
        self.assertIsNone(wrong_ring["performance"])

    def test_wire_invalid_angle_and_missing_field(self):
        for config, field in (
            ({**example_configuration(), "pressure_angle_deg": 0}, "pressure_angle_deg"),
            ({**example_configuration(), "pressure_angle_deg": 90}, "pressure_angle_deg"),
            ({}, "configuration"),
        ):
            with self.subTest(config=config), self.assertRaises(InputError) as raised:
                analyze(config)
            self.assertEqual(raised.exception.field, field)
