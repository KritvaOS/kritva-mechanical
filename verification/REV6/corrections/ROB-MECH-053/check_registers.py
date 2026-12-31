"""Check the register corrections made under ROB-MECH-053. Standard library only; reads files, writes none.
usage: check_registers.py <repo_root>
Exit 0 when every check passes, 1 otherwise. Wheel centres come from data/DA-04.json here, which
step_check.py measured from the corrected STEP, or from the 28 December logs if that file is absent.
The script first confirms that the STEP is the file that was measured."""
import csv, hashlib, json, sys
from pathlib import Path

root = Path(sys.argv[1])
concepts = root / "feasibility" / "concepts"
failed = 0


def report(ok, text):
    global failed
    failed += not ok
    print("PASS" if ok else "FAIL", text)


def rows(concept):
    with open(concepts / concept / "REV6_JOINT_FRAME_REGISTER.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


# REV6-Q-04: the quadruped register is one tree from BODY, and each leg keeps to its own names.
for concept in ("QR-02", "QR-04"):
    joints = rows(concept)
    children = [r["child_link"] for r in joints]
    roots = sorted({r["parent_link"] for r in joints} - set(children))
    report(len(joints) == 12 and len(set(children)) == 12, f"{concept}: 12 joints, no child link repeated")
    report(roots == ["BODY"], f"{concept}: parent links that no row defines: {roots} (expected ['BODY'])")
    reached, grew = {"BODY"}, True
    while grew:
        new = {r["child_link"] for r in joints if r["parent_link"] in reached} - reached
        reached |= new
        grew = bool(new)
    report(set(children) <= reached, f"{concept}: {len(set(children) & reached)} of 12 child links reached from BODY")
    mixed = [r["joint_id"] for r in joints
             if any(n != "BODY" and n[:3] != r["joint_id"][:3] for n in (r["parent_link"], r["child_link"]))]
    report(not mixed, f"{concept}: joints whose links are not named for their own leg: {mixed}")

# REV6-Q-01 and Q-02: leg names match their quadrant, and paired axes point the same way left and right.
SIDES = {"FL": (1, 1), "FR": (1, -1), "RL": (-1, 1), "RR": (-1, -1)}
for concept in ("QR-02", "QR-04"):
    wrong = [r["joint_id"] for r in rows(concept) if any(
        float(r[f"origin_{a}_mm"]) * s <= 0 for a, s in zip("xy", SIDES[r["joint_id"][:2]]))]
    report(not wrong, f"{concept}: joints outside the quadrant of their label: {wrong}")

# REV6-Q-02 and A-02: a left joint and its right partner have the same axis vector.
for concept in ("DA-01", "DA-04", "QR-02", "QR-04"):
    axis = {r["joint_id"]: tuple(float(r[f"axis_{a}"]) for a in "xyz") for r in rows(concept)}
    partner = {j: j.replace("LEFT", "RIGHT") if "LEFT" in j else j[:1].replace("L", "R") + j[1:] if concept[0] == "D"
               else j[0] + j[1].replace("L", "R") + j[2:] for j in axis}
    pairs = {j: k for j, k in partner.items() if j != k}
    odd = [j for j, k in pairs.items() if axis[j] != axis[k]]
    report(len(pairs) == len(axis) // 2 and not odd, f"{concept}: {len(pairs)} left and right pairs, unequal axes: {odd}")

# REV6-N-06: each DA-04 drive origin is the midpoint of its two wheel centres.
measured = root / "verification/REV6/corrections/ROB-MECH-053/data/DA-04.json"
if not measured.exists():
    measured = root / "verification/REV6/logs/data/DA-04.json"
data = json.loads(measured.read_text(encoding="utf-8"))
step = concepts / "DA-04/REV6_DESIGN/DA-04_REV6_ASSEMBLY.step"
report(hashlib.sha256(step.read_bytes()).hexdigest() == data["step_sha256"], "DA-04: STEP is the file that was measured")
joints = {r["joint_id"]: r for r in rows("DA-04")}
for side, joint in (("L", "BASE_LEFT_DRIVE"), ("R", "BASE_RIGHT_DRIVE")):
    wheels = [p["centre"] for p in data["parts"] if p["name"].startswith(f"DA04-WHEEL-{side}-")]
    middle = [sum(c) / len(wheels) for c in zip(*wheels)]
    origin = [float(joints[joint][f"origin_{a}_mm"]) for a in "xyz"]
    report(len(wheels) == 2 and max(abs(a - b) for a, b in zip(middle, origin)) <= 0.01,
           f"DA-04 {joint}: origin {origin}, wheel centres {wheels}")

print("RESULT:", "all checks passed" if not failed else f"{failed} failed")
sys.exit(1 if failed else 0)
