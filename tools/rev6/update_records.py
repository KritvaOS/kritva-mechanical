#!/usr/bin/env python3
"""Refresh the records that describe a Rev6 model after build_all_cad.py has run.

Usage: python tools/rev6/update_records.py [--check] [CONCEPT ...]

For each concept this rewrites REV6_DESIGN/PART_REGISTER.csv, the part list, part count and
envelope in REV6_DESIGN/MODEL_CONFIG.json, and the preview image. Part data comes from model.py
and the envelope from re-importing the exported STEP. With --check nothing is written, and the
exit code is 1 if the CSV or JSON would change. Registers, specifications and approvals are not touched.
"""
from pathlib import Path
import csv
import importlib.util
import io
import json
import sys

import cadquery as cq

CONCEPTS = Path(__file__).resolve().parents[2] / "feasibility" / "concepts"
BUILDERS = {"DA-01": "build_da01", "DA-04": "build_da04", "QR-02": "build_qr02", "QR-04": "build_qr04"}


def build(concept):
    source = CONCEPTS / concept / "REV6_DESIGN" / "model.py"
    spec = importlib.util.spec_from_file_location("rev6_model", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, BUILDERS[concept])()


def part_register(parts):
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=list(parts[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(parts)
    return out.getvalue()


def model_config(concept, parts):
    design = CONCEPTS / concept / "REV6_DESIGN"
    config = json.loads((design / "MODEL_CONFIG.json").read_text(encoding="utf-8"))
    step = cq.importers.importStep(str(design / f"{concept}_REV6_ASSEMBLY.step"))
    box = cq.Compound.makeCompound(step.vals()).BoundingBox()
    config["parts"] = parts
    config["part_count"] = len(parts)
    config["generated_step_envelope_mm"] = {
        "X_forward": round(box.xlen, 1), "Y_left": round(box.ylen, 1), "Z_up": round(box.zlen, 1)}
    return json.dumps(config, indent=2)


def colour(kind):
    for words, value in ((("wheel",), "#6b6b6b"), (("foot", "tool", "end-effector"), "#2e8b57"),
                         (("link",), "#708090"), (("envelope", "flange", "shaft", "bearing", "motor"), "#daa520"),
                         (("body", "enclosure", "chassis", "torso", "base"), "#5f9ea0")):
        if any(w in kind for w in words):
            return value
    return "#778899"


def preview(concept, assembly, parts):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib.colors import to_rgb
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    def split(triangle, limit=30.0):
        """Cut large triangles: matplotlib sorts by triangle centre, so large ones hide the wrong parts."""
        sides = [np.linalg.norm(triangle[i] - triangle[i - 1]) for i in range(3)]
        longest = int(np.argmax(sides))
        if sides[longest] <= limit:
            return [triangle]
        p, q, r = triangle[longest], triangle[longest - 1], triangle[longest - 2]
        middle = (p + q) / 2
        return split(np.array([p, middle, r])) + split(np.array([middle, q, r]))

    light = np.array([0.35, -0.45, 0.82])

    kinds = {p["part_id"]: p["type"] for p in parts}
    figure = plt.figure(figsize=(11, 9))
    axes = figure.add_subplot(projection="3d", computed_zorder=False)
    triangles, colours = [], []
    for name, item in assembly.objects.items():
        if item.obj is None or "KEEP_OUT" in name or "RESERVATION" in name:
            continue
        points, faces = item.obj.tessellate(0.5, 0.3)
        points = np.array([p.toTuple() for p in points])
        base = np.array(to_rgb(colour(kinds[name])))
        for face in faces:
            normal = np.cross(points[face[1]] - points[face[0]], points[face[2]] - points[face[0]])
            shade = 0.65 + 0.35 * abs(normal @ light) / max(np.linalg.norm(normal), 1e-9)
            small = split(points[list(face)])
            triangles += small
            colours += [base * shade] * len(small)
    axes.add_collection3d(Poly3DCollection(triangles, facecolors=colours, edgecolors=colours, linewidths=0.3))
    everything = np.concatenate(triangles)
    low, high = everything.min(0), everything.max(0)
    margin = 0.05 * (high - low).max()
    low, high = low - margin, high + margin
    axes.set(xlim=(low[0], high[0]), ylim=(low[1], high[1]), zlim=(low[2], high[2]),
             xlabel="X · forward (mm)", ylabel="Y · left (mm)", zlabel="Z · up (mm)")
    axes.set_box_aspect(high - low)
    axes.view_init(elev=22, azim=-55)
    axes.locator_params(nbins=6)
    axes.set_title(f"{concept} | Rev6 parametric assembly, front is +X", fontweight="bold", fontsize=15)
    figure.text(0.01, 0.02, "Static concept assembly · placeholder joints · not for manufacture", color="#8b4513", fontsize=9)
    figure.savefig(CONCEPTS / concept / "REV6_DESIGN" / f"{concept}_REV6_ASSEMBLY_PREVIEW.png", dpi=120, metadata={"Software": None})
    plt.close(figure)


def main():
    arguments = sys.argv[1:]
    check = "--check" in arguments
    stale = 0
    for concept in [a for a in arguments if a != "--check"] or list(BUILDERS):
        assembly, parts = build(concept)
        design = CONCEPTS / concept / "REV6_DESIGN"
        for name, text in (("PART_REGISTER.csv", part_register(parts)), ("MODEL_CONFIG.json", model_config(concept, parts))):
            path = design / name
            same = path.read_bytes().decode("utf-8").rstrip("\n") == text.rstrip("\n")
            stale += not same
            if not check and not same:
                end = "\n" if path.read_bytes().endswith(b"\n") else ""
                path.write_bytes((text.rstrip("\n") + end).encode("utf-8"))
            print(f"{concept} {name}: {'up to date' if same else 'differs' if check else 'updated'}")
        if not check:
            preview(concept, assembly, parts)
    sys.exit(1 if check and stale else 0)


if __name__ == "__main__":
    main()
