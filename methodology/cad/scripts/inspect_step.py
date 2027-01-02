#!/usr/bin/env python3
"""Inspect a STEP file: solids, validity, volume, bounding box, units, STEP round trip.

Usage: inspect_step.py IN.step OUT.json [--roundtrip]
Exit code is non-zero if the file cannot be read or has no solid.
"""
import argparse, hashlib, json, re, sys, tempfile, os
import cadquery as cq


def step_units(path):
    """Length unit declared in the STEP header section (text scan, first 2 MB of data)."""
    with open(path, "r", errors="replace") as f:
        txt = f.read(2_000_000)
    m = re.search(r"SI_UNIT\(\.?(\w*)\.?,\.?METRE\.?\)|LENGTH_UNIT\(\).{0,80}?SI_UNIT\(\.(\w+)\.,\.METRE\.\)", txt, re.S)
    prefix = None
    if m:
        prefix = m.group(1) or m.group(2)
    elif re.search(r"\.MILLI\.\s*,\s*\.METRE\.", txt):
        prefix = "MILLI"
    return {"MILLI": "mm", "": "m", None: "unknown"}.get(prefix, str(prefix))


def summarize(shape):
    solids = shape.solids().vals()
    bb = shape.val().BoundingBox()
    return {
        "n_solids": len(solids),
        "n_invalid_solids": sum(0 if s.isValid() else 1 for s in solids),
        "n_faces": len(shape.faces().vals()),
        "volume_mm3": sum(s.Volume() for s in solids),
        "bbox_mm": [bb.xlen, bb.ylen, bb.zlen],
        "bbox_min_mm": [bb.xmin, bb.ymin, bb.zmin],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("step")
    ap.add_argument("out")
    ap.add_argument("--roundtrip", action="store_true")
    a = ap.parse_args()
    shape = cq.importers.importStep(a.step)
    res = {"file": os.path.basename(a.step),
           "sha256": hashlib.sha256(open(a.step, "rb").read()).hexdigest(),
           "declared_length_unit": step_units(a.step),
           **summarize(shape)}
    if res["n_solids"] == 0:
        print("ERROR: no solid in", a.step, file=sys.stderr)
        return 2
    if a.roundtrip:
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "rt.step")
            cq.exporters.export(shape, p)
            rt = summarize(cq.importers.importStep(p))
        res["roundtrip"] = {
            "n_solids": rt["n_solids"],
            "volume_rel_diff": abs(rt["volume_mm3"] - res["volume_mm3"]) / res["volume_mm3"],
            "bbox_max_abs_diff_mm": max(abs(x - y) for x, y in zip(rt["bbox_mm"], res["bbox_mm"])),
        }
    json.dump(res, open(a.out, "w"), indent=2)
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
