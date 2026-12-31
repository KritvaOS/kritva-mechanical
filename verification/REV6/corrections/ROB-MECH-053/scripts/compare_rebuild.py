"""Compare a rebuilt STEP with the submitted STEP, part by part, by geometry and not by hash. Read-only.
usage: compare_rebuild.py <submitted_repo_root> <rebuilt_repo_root> <concept> <submitted.json> <rebuilt.json>
The two JSON files come from step_check.py. Exit 0 when every part matches, 1 otherwise."""
import json, sys
import cadquery as cq

old_root, new_root, concept, old_json, new_json = sys.argv[1:6]
TOL_MM, TOL_VOLUME, TOL_DIFFERENCE = 0.001, 1e-6, 1e-6  # mm, relative volume, relative symmetric difference


def solids(root):
    a = cq.Assembly.importStep(f"{root}/feasibility/concepts/{concept}/REV6_DESIGN/{concept}_REV6_ASSEMBLY.step")
    return {n.split("/")[-1]: o.obj.moved(o.loc) for n, o in a.objects.items() if o.obj is not None}


A, B = (json.load(open(p)) for p in (old_json, new_json))
a, b = ({p["name"]: p for p in j["parts"]} for j in (A, B))
bad, worst = [], dict(bbox=0.0, centre=0.0, volume=0.0, difference=0.0)
if set(a) != set(b):
    bad.append(("part names", sorted(set(a) ^ set(b))))
s, t = solids(old_root), solids(new_root)
for name in sorted(set(a) & set(b)):
    p, q = a[name], b[name]
    d = dict(bbox=max(abs(x - y) for x, y in zip(p["bbox"], q["bbox"])),
             centre=max(abs(x - y) for x, y in zip(p["centre"], q["centre"])),
             volume=abs(p["volume"] - q["volume"]) / p["volume"])
    common = s[name].intersect(t[name]).Volume()
    d["difference"] = abs(s[name].Volume() + t[name].Volume() - 2 * common) / p["volume"]
    worst = {k: max(worst[k], d[k]) for k in worst}
    same = p["faces"] == q["faces"] and p["solids"] == q["solids"] and q["valid"] and len(p["cyl"]) == len(q["cyl"])
    if not same or d["bbox"] > TOL_MM or d["centre"] > TOL_MM or d["volume"] > TOL_VOLUME or d["difference"] > TOL_DIFFERENCE:
        bad.append((name, d))
print(concept, "parts", len(a), "submitted,", len(b), "rebuilt; all rebuilt solids valid", B["all_valid"])
print("  overall size", A["size"], "submitted,", B["size"], "rebuilt")
print("  largest difference: bounding box %(bbox).4g mm, centre %(centre).4g mm, volume %(volume).3g relative, symmetric difference %(difference).3g relative" % worst)
print("  STEP hash equal:", A["step_sha256"] == B["step_sha256"], "(not required: the STEP carries an export time)")
print("  RESULT:", "same geometry" if not bad else f"{len(bad)} parts differ")
for x in bad:
    print("   ", *x)
sys.exit(1 if bad else 0)
