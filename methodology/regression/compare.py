#!/usr/bin/env python3
"""Compare a results folder with the committed baselines using regression/tolerances.yaml.

  compare.py RESULTS_DIR                 exit 1 if any metric leaves its tolerance
  compare.py RESULTS_DIR --write-baseline  store the finest-mesh metrics as the new baseline
"""
import glob, json, os, sys, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
res_dir = sys.argv[1]
write = "--write-baseline" in sys.argv
tol = yaml.safe_load(open(os.path.join(HERE, "tolerances.yaml")))
base_dir = os.path.join(HERE, "baseline")


def finest(metrics_path):
    m = json.load(open(metrics_path))
    r = m["runs"][-1]
    keep = set(tol["relative"]) | set(tol["absolute"]) | set(tol["floor"]) | set(tol["warn_relative"]) | {"h_mm"}
    return {"case_id": m["case_id"], "tool_versions": m["tool_versions"], "finest": {k: v for k, v in r.items() if k in keep}}


def cad_entries():
    for p in sorted(glob.glob(os.path.join(res_dir, "cad", "*.json"))):
        d = json.load(open(p))
        yield os.path.basename(p), {"volume_mm3": d["volume_mm3"], "n_solids": d["n_solids"]}

bad = 0
if write:
    os.makedirs(base_dir, exist_ok=True)
    for p in sorted(glob.glob(os.path.join(res_dir, "structural", "*", "metrics.json"))):
        b = finest(p)
        json.dump(b, open(os.path.join(base_dir, b["case_id"] + ".json"), "w"), indent=2)
    json.dump(dict(cad_entries()), open(os.path.join(base_dir, "cad.json"), "w"), indent=2)
    print("baselines written to", base_dir)
    sys.exit(0)

for p in sorted(glob.glob(os.path.join(base_dir, "*.json"))):
    name = os.path.basename(p)
    base = json.load(open(p))
    if name == "cad.json":
        new = dict(cad_entries())
        for f, b in base.items():
            n = new.get(f)
            if n is None:
                print(f"FAIL cad/{f}: missing"); bad += 1; continue
            rel = abs(n["volume_mm3"] - b["volume_mm3"]) / b["volume_mm3"]
            ok = rel <= tol["relative"]["volume_mm3"] and n["n_solids"] == b["n_solids"]
            print(f"{'ok  ' if ok else 'FAIL'} cad/{f}: volume rel diff {rel:.2e}, solids {n['n_solids']} (baseline {b['n_solids']})")
            bad += not ok
        continue
    mp = os.path.join(res_dir, "structural", base["case_id"], "metrics.json")
    if not os.path.exists(mp):
        print(f"FAIL {base['case_id']}: no results"); bad += 1; continue
    new = finest(mp)
    dv = {k: (base["tool_versions"][k], new["tool_versions"][k]) for k in base["tool_versions"]
          if k in ("calculix", "gmsh", "meshio", "numpy") and base["tool_versions"][k] != new["tool_versions"][k]}
    if dv:
        print(f"note {base['case_id']}: tool versions differ from baseline: {dv}")
    b, n = base["finest"], new["finest"]
    missing = [k for k in b if k not in n]
    if missing:
        print(f"FAIL {base['case_id']}: metrics missing from new results: {missing}"); bad += 1; continue
    for k, t in tol["relative"].items():
        if k not in b: continue
        bv, nv = (b[k], n[k]) if isinstance(b[k], list) else ([b[k]], [n[k]])
        if len(bv) != len(nv):
            print(f"FAIL {base['case_id']}.{k}: {len(nv)} values, baseline has {len(bv)}"); bad += 1; continue
        worst = max(abs(x - y) / abs(y) for x, y in zip(nv, bv))
        ok = worst <= t
        print(f"{'ok  ' if ok else 'FAIL'} {base['case_id']}.{k}: max rel diff {worst:.2e} (tol {t})"); bad += not ok
    for k, t in tol["absolute"].items():
        if k in n:
            ok = n[k] <= t; print(f"{'ok  ' if ok else 'FAIL'} {base['case_id']}.{k}: {n[k]:.2e} (limit {t})"); bad += not ok
    for k, t in tol["floor"].items():
        if k in n:
            ok = n[k] >= t; print(f"{'ok  ' if ok else 'FAIL'} {base['case_id']}.{k}: {n[k]:.3g} (floor {t})"); bad += not ok
    for k, t in tol["warn_relative"].items():
        if k in b and abs(n[k] - b[k]) / b[k] > t:
            print(f"warn {base['case_id']}.{k}: {b[k]} -> {n[k]}")
sys.exit(1 if bad else 0)
