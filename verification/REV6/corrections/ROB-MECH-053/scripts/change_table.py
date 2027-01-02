"""List every part and joint-register field that differs between two versions. Standard library only.
usage: change_table.py <concept> <before.json> <after.json> <before_register.csv> <after_register.csv>
The JSON files come from step_check.py. Prints CSV: item, field, before, after. Hole edge ratio is the outer
edge of the flange holes divided by the flange radius: above 1 the hole breaks the edge."""
import csv, json, math, sys

concept, before, after, reg_before, reg_after = sys.argv[1:6]
out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(["item", "field", "before", "after"])


def show(v):
    return " x ".join(f"{round(x, 3) + 0.0:g}" for x in v) if isinstance(v, (list, tuple)) else f"{v:g}" if isinstance(v, float) else str(v)


def describe(p):
    b = p["bbox"]
    d = {"centre_mm": [round((b[2 * i] + b[2 * i + 1]) / 2, 2) + 0.0 for i in range(3)],
         "size_mm": [round(b[2 * i + 1] - b[2 * i], 2) for i in range(3)]}
    if p["name"].endswith("OUTPUT_FLANGE"):
        big = max(p["cyl"], key=lambda c: c[2])
        small = min(c[2] for c in p["cyl"])
        reach = 0
        for point, axis, r in p["cyl"]:
            if r == small:
                off = [i - j for i, j in zip(point, big[0])]
                along = sum(i * j for i, j in zip(off, axis))
                reach = max(reach, math.sqrt(sum(i * i for i in off) - along ** 2) + r)
        d["hole_edge_ratio"] = round(reach / big[2], 4)
    return d


a, b = ({p["name"]: describe(p) for p in json.load(open(f))["parts"]} for f in (before, after))
for name in sorted(set(a) | set(b)):
    if name not in a or name not in b:
        out.writerow([name, "part", "absent" if name not in a else "present", "absent" if name not in b else "present"])
        continue
    for field in b[name]:
        if a[name].get(field) != b[name][field]:
            out.writerow([name, field, show(a[name].get(field)), show(b[name][field])])
r, s = ({row["joint_id"]: row for row in csv.DictReader(open(f, encoding="utf-8"))} for f in (reg_before, reg_after))
for joint in sorted(set(r) | set(s)):
    for field in s[joint]:
        if r[joint][field] != s[joint][field]:
            out.writerow([f"register {joint}", field, r[joint][field], s[joint][field]])
