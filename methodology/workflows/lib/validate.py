#!/usr/bin/env python3
"""Physical and analytic checks on a results folder. Exit 1 if any required check fails."""
import json, os, sys

out = sys.argv[1]
bad = 0
def chk(name, ok, detail):
    global bad
    print(f"{'ok  ' if ok else 'FAIL'} {name}: {detail}"); bad += not ok
def load(*p):
    path = os.path.join(out, *p)
    if not os.path.exists(path):
        chk("/".join(p), False, "missing"); return None
    return json.load(open(path))

# CAD
for name in ("so101_upper_arm", "odri_lower_leg", "odri_biped_assembly"):
    d = load("cad", name + ".json")
    if not d: continue
    chk(f"cad/{name} units", d["declared_length_unit"] == "mm", d["declared_length_unit"])
    chk(f"cad/{name} solids", d["n_solids"] >= 1, d["n_solids"])
    if name != "odri_biped_assembly":
        chk(f"cad/{name} valid", d["n_invalid_solids"] == 0, f"{d['n_invalid_solids']} invalid")
    rt = d["roundtrip"]
    chk(f"cad/{name} STEP round trip", rt["n_solids"] == d["n_solids"] and rt["volume_rel_diff"] < 1e-3,
        f"solids {rt['n_solids']}/{d['n_solids']}, volume rel diff {rt['volume_rel_diff']:.1e}")

# Static cases
for cid, conv_tol in (("beam_validation", 0.02), ("so101_upper_arm", 0.02), ("odri_lower_leg", 0.03)):
    m = load("structural", cid, "metrics.json")
    if not m: continue
    runs = m["runs"]
    chk(f"{cid} equilibrium", all(r["equilibrium_rel_err"] < 1e-4 for r in runs), f"max {max(r['equilibrium_rel_err'] for r in runs):.1e}")
    chk(f"{cid} mesh quality", all(r["quality_minSICN_min"] > 0.005 for r in runs), f"min SICN {min(r['quality_minSICN_min'] for r in runs):.3f}")
    chk(f"{cid} small displacement", all(r["max_disp_over_bbox"] < 0.05 for r in runs), f"max disp/bbox {max(r['max_disp_over_bbox'] for r in runs):.3f}")
    t = [r["load_patch_mean_disp_mm"] for r in runs]
    chk(f"{cid} mesh convergence", abs(t[-1] - t[-2]) / abs(t[-1]) < conv_tol, f"last two meshes differ {abs(t[-1]-t[-2])/abs(t[-1]):.2%} (limit {conv_tol:.0%})")
    if "analytic_tip_disp_mm" in m:
        e = abs(t[-1] - m["analytic_tip_disp_mm"]) / m["analytic_tip_disp_mm"]
        chk(f"{cid} vs Euler-Bernoulli", e < 0.02, f"FE {t[-1]:.5f} mm, analytic {m['analytic_tip_disp_mm']:.5f} mm, diff {e:.2%}")

# Modal
m = load("structural", "beam_modal_validation", "metrics.json")
if m:
    f1 = m["runs"][-1]["frequencies_Hz"][0]
    e = abs(f1 - m["analytic_f1_Hz"]) / m["analytic_f1_Hz"]
    chk("beam_modal first bending frequency", e < 0.02, f"FE {f1:.1f} Hz, analytic {m['analytic_f1_Hz']} Hz, diff {e:.2%}")
m = load("structural", "so101_upper_arm_modal", "metrics.json")
if m:
    f = [r["frequencies_Hz"][0] for r in m["runs"]]
    chk("so101_upper_arm_modal mode-1 convergence", all(x > 1 for x in f) and abs(f[-1] - f[-2]) / f[-1] < 0.02, f"{f}")
sys.exit(1 if bad else 0)
