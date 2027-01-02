"""Check the register corrections made under ROB-MECH-053. Standard library only; reads files, writes none.
usage: check_registers.py <repo_root>
Exit 0 when every check passes, 1 otherwise. Wheel centres come from logs/data/DA-04.json, which
step_check.py measured from the submitted STEP. The script first confirms that the STEP is that file."""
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

# REV6-N-06: each DA-04 drive origin is the midpoint of its two wheel centres.
data = json.loads((root / "verification/REV6/logs/data/DA-04.json").read_text(encoding="utf-8"))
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
