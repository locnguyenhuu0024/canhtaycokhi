"""Build the Joint 01 SolidCraft parts and static assembly, in millimetres."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import json
from math import cos, radians, sin
from pathlib import Path
import subprocess
import struct


ROOT = Path(__file__).resolve().parent
PORTABLE_CLI = Path("D:/solidcraft-0.58.0-windows-x64-portable/solidcraft-cli.exe")
MODULE = 1.25
TEETH = (18, 27, 72)
PLANET_CENTRE = MODULE * sum(TEETH[:2]) / 2
BOLT_CIRCLE = 52.75
CAP_RADIUS = MODULE * (TEETH[2] / 2 + 1.25) + 9.5


def cmd(command, **params):
    return {"command": command, "params": params}


def parameter(name, value, comment):
    return cmd("parameters.add", name=name, expression=f"{value} mm", comment=comment)


def cylinder(name, diameter, height, z=0, xy=(0, 0), operation="new", target=None):
    params = dict(name=name, diameter=diameter, height=height, base=[*xy, z],
                  operation=operation)
    if target is None:
        params["body_name"] = name
    else:
        params["targets"] = [target]
    return cmd("solid.cylinder", **params)


def circle_positions(radius):
    for angle in (0, 120, 240):
        yield (radius * cos(radians(angle)), radius * sin(radians(angle)))


def gear(name, teeth, **options):
    return [
        cmd("gear.insert", name=f"{name} gear", module=MODULE, teeth=teeth,
            pressure_angle=20, face_width=9, flank_points=12, **options),
        cmd("component.activate", component=f"{name} gear"),
        cmd("body.rename", body="Body1", name=name),
    ]


def sun():
    return [
        *gear("Sun", TEETH[0], backlash=0.16),
        cylinder("Thrust shoulder", 17, 6.1, 8.7, operation="join", target="Sun"),
        cylinder("Input journal", 12, 17.5, 14.5, operation="join", target="Sun"),
    ], [8, 0, 0]


def planet():
    return gear("Planet", TEETH[1], backlash=0.16, bore_diameter=5.35), [10, 0, 0]


def ring():
    steps = gear("Ring", TEETH[2], internal=True, backlash=0.12, rim_thickness=9.5)
    for index, xy in enumerate(circle_positions(BOLT_CIRCLE), 1):
        steps.append(cylinder(f"Ring bolt hole {index}", 4.5, 11, -1, xy, "cut", "Ring"))
    return steps, [0, 52, 0]


def cap(name, bore):
    steps = [
        parameter("journal_clearance", bore, "Diametral opening in mm. Calibrate with a coupon."),
        cylinder(name, 2 * CAP_RADIUS, 5),
    ]
    for index, xy in enumerate(circle_positions(BOLT_CIRCLE), 1):
        steps.append(cylinder(f"Ring seat {index}", 6.6, 6.3, 4.7, xy, "join", name))
    for index, xy in enumerate(circle_positions(BOLT_CIRCLE), 1):
        steps.append(cylinder(f"Cap bolt hole {index}", 4.5, 13, -1, xy, "cut", name))
    steps.append(cylinder("Journal opening", "journal_clearance", 7, -1,
                          operation="cut", target=name))
    return steps, [20, 0, 0]


def carrier(name, output):
    steps = [cylinder(name, 72, 5)]
    if output:
        steps.append(cylinder("Output journal", 16, 19.3, 4.7,
                              operation="join", target=name))
    else:
        steps.append(cylinder("Input shoulder opening", 19, 7, -1,
                              operation="cut", target=name))
    for index, xy in enumerate(circle_positions(PLANET_CENTRE), 1):
        steps.append(cylinder(f"Planet screw hole {index}", 3.4, 7, -1, xy, "cut", name))
        if not output:
            steps.append(cylinder(f"Screw head recess {index}", 5.9, 4.5, 1.5,
                                  xy, "cut", name))
    if output:
        steps.append(cmd("sketch.create", plane="XY", offset=5, name="Nut pockets"))
        for xy in circle_positions(PLANET_CENTRE):
            steps.append(cmd("sketch.polygon.circumscribed", center=list(xy),
                             diameter=5.9, sides=6, angle=0))
        steps.extend([
            cmd("sketch.finish"),
            cmd("solid.extrude", sketch="Nut pockets", name="Recess M3 nuts",
                operation="cut", direction="negative", distance=3, targets=[name]),
        ])
    return steps, [15, 0, 0]


def coupon():
    name = "Fit coupon"
    # Nine holes laid out in three rows with a common left-to-right clearance order.
    steps = [cmd("solid.box", name=name, body_name=name, operation="new",
                 length=66, width=54, height=5, corner=[-33, -27, 0])]
    for y, sizes in ((-21, (5.20, 5.35, 5.50)), (-8, (12.30, 12.45, 12.60)),
                     (11, (16.30, 16.45, 16.60))):
        for x, diameter in zip((-21, 0, 21), sizes):
            steps.append(cylinder(f"Fit bore {diameter:.2f}", diameter, 7, -1,
                                  (x, y), "cut", name))
    return steps, [30, 23, 0]


def run(cli, steps, directory, stem, *, save=True):
    arguments = [str(cli), "run", "-", "--param-check", "strict", "--results"]
    if save:
        arguments.extend(["--save", f"{stem}.sc"])
    result = subprocess.run(arguments, input=json.dumps({"commands": steps}),
                            text=True, encoding="utf-8", cwd=directory,
                            capture_output=True, check=False)
    if result.returncode:
        raise RuntimeError(f"{stem}: {result.stderr}\n{result.stdout[-3000:]}")
    return json.loads(result.stdout)


def check_stl(path):
    data = path.read_bytes()
    triangles, = struct.unpack_from("<I", data, 80)
    assert triangles and len(data) == 84 + 50 * triangles, path
    edges = Counter()
    z_values = []
    for facet in struct.iter_unpack("<12fH", data[84:]):
        points = [tuple(round(value, 4) for value in facet[i:i + 3]) for i in (3, 6, 9)]
        if len(set(points)) != 3:
            continue
        z_values.extend(point[2] for point in points)
        for a, b in zip(points, points[1:] + points[:1]):
            edges[tuple(sorted((a, b)))] += 1
    assert min(z_values) >= -0.001 and abs(min(z_values)) <= 0.001, path
    edge_counts = Counter(edges.values())
    assert set(edge_counts) == {2}, (path, edge_counts)


def build_part(cli, directory, spec):
    stem, (steps, face), body = spec
    steps = [
        *steps,
        cmd("body.print_face", body=body, point=face),
        cmd("body.print_faces"),
        cmd("document.inspect", measure=True, timeline="summary"),
        cmd("file.export", path=f"{stem}.stl", chord=0.03, lay_on_print_faces=True),
    ]
    result = run(cli, steps, directory, stem)
    marks, inspection, export = result[-3:]
    assert marks["all_set"], marks
    assert export["print_faces"] == [body], export
    bodies = inspection["bodies"]
    assert len(bodies) == 1 and bodies[0]["closed"] and bodies[0]["volume_mm3"] > 0, bodies
    assert not [feature for feature in inspection["timeline"] if feature.get("error")]
    check_stl(directory / f"{stem}.stl")
    print(f"{stem}: {bodies[0]['volume_mm3']:.2f} mm³")


def transform(z, xy, turn, flip):
    angle = radians(turn)
    c, s = cos(angle), sin(angle)
    direction = -1 if flip else 1
    return [
        c, -direction * s, 0, xy[0],
        s, direction * c, 0, xy[1],
        0, 0, direction, z,
    ]


def placement(stem, name, z=0, xy=(0, 0), turn=0, flip=False):
    return cmd("component.insert_design", path=f"{stem}.sc", name=name,
               matrix=transform(z, xy, turn, flip))


def assembly_steps(sun_phase, planet_phase):
    steps = [
        placement("input-cap", "Input cap"),
        placement("input-carrier", "Input carrier", 10.5, flip=True),
        placement("ring", "Ring", 11),
        placement("sun", "Sun", 20, turn=sun_phase, flip=True),
    ]
    for index, xy in enumerate(circle_positions(PLANET_CENTRE)):
        steps.append(placement("planet", f"Planet {index + 1}", 11, xy,
                               turn=planet_phase + 120 * index))
    steps.extend([
        placement("output-carrier", "Output carrier", 20.5),
        placement("output-cap", "Output cap", 31, flip=True),
    ])
    return steps


def sweep_steps():
    for step in range(11):
        carrier_angle = step / 2
        for index, planet_angle in enumerate((0, 120, 240), 1):
            direction = radians(planet_angle + carrier_angle)
            xy = (PLANET_CENTRE * cos(direction), PLANET_CENTRE * sin(direction))
            yield cmd("occurrence.move", occurrence=f"Planet {index}:1",
                      to_matrix=transform(11, xy, planet_angle - 5 * carrier_angle / 3, False))
        for name, z, angle, flip in (
            ("Sun", 20, 5 * carrier_angle, True),
            ("Input carrier", 10.5, carrier_angle, True),
            ("Output carrier", 20.5, carrier_angle, False),
        ):
            yield cmd("occurrence.move", occurrence=f"{name}:1",
                      to_matrix=transform(z, (0, 0), angle, flip))
        yield cmd("inspect.interference", budget_s=45)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", type=Path, default=PORTABLE_CLI)
    parser.add_argument("--out", type=Path, default=ROOT)
    parser.add_argument("--assembly-only", action="store_true")
    args = parser.parse_args()
    cli, directory = args.cli.resolve(), args.out.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    if not args.assembly_only:
        parts = [
            ("sun", sun(), "Sun"),
            ("planet", planet(), "Planet"),
            ("ring", ring(), "Ring"),
            ("input-cap", cap("Input cap", 12.45), "Input cap"),
            ("output-cap", cap("Output cap", 16.45), "Output cap"),
            ("input-carrier", carrier("Input carrier", False), "Input carrier"),
            ("output-carrier", carrier("Output carrier", True), "Output carrier"),
            ("fit-coupon", coupon(), "Fit coupon"),
        ]
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(lambda part: build_part(cli, directory, part), parts))
    stem = "joint-01"
    steps = assembly_steps(0, 0)
    reports = run(cli, [*steps, *sweep_steps()], directory, stem, save=False)
    inspections = [report for report in reports if "pairs_candidate" in report]
    assert len(inspections) == 11
    for index, report in enumerate(inspections):
        if report["count"] or report["unchecked"] or report["truncated"]:
            raise RuntimeError(f"Carrier {index / 2:g}°: {report}")
    print("11 assembly poses: no overlaps or unchecked pairs")
    run(cli, [
        *steps,
        cmd("file.export", path=f"{stem}.step"),
        cmd("file.save", path=f"{stem}.sc", linked_bodies=False),
    ], directory, stem, save=False)


if __name__ == "__main__":
    main()
