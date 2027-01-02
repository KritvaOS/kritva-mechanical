# ROB-MECH-053: dispositions of the Rev6 mechanical findings

Status: preliminary, unvalidated design data. NOT FOR FABRICATION, POWER-UP OR CONNECTION.
Date: 31 December 2026
Prepared by: Claude, who also prepared the findings and made these corrections. This is not an independent check.
Reference commit: `b5428f58c01bf71f08e3549790ac47fbe9d33349` (pull request 95), named by the owner as a reference for the corrections only. The reference package at `b5428f58c01bf71f08e3549790ac47fbe9d33349` is now included in main through pull request 95 (merge commit `102ac2b22ccfa454eeeed7f722f8dc91216c0540`, 2 January 2027). It remains a preliminary, unvalidated design reference. Its merge does not constitute design approval, finding closure or authorization for physical work.

All 20 findings assigned to ROB-MECH-053 were compared again with the files at the reference commit, and each one still holds. Contacts, overlaps and STEP dimensions were not measured again: they come from the 28 December logs, and the four STEP files still have the hashes recorded there. Severity and wording stay as in [DEFECT_REGISTER.md](../../DEFECT_REGISTER.md), and that file is not edited here.

## What this change corrects

Registers and specification text only. No CAD source, STEP, STL, preview, configuration, part register or board file changes.

| Finding | File | Before | After | Basis |
|---|---|---|---|---|
| REV6-Q-04 (part) | QR-02 and QR-04 `REV6_JOINT_FRAME_REGISTER.csv`, HFE rows (8) | Parent link `HIP_CARRIER`, which no row defines | `FL_HIP_CARRIER`, `FR_HIP_CARRIER`, `RL_HIP_CARRIER`, `RR_HIP_CARRIER` | The child link names in the HAA rows of the same file |
| REV6-Q-04 (part) | QR-02 and QR-04 `REV6_DESIGN_SPEC.md`, section 3 | Lists hip carriers as contents | Lists the hip joint envelopes that exist, and says that the carriers are not modelled | `PART_REGISTER.csv` |
| REV6-Q-06 (part) | QR-02 `REV6_DESIGN_SPEC.md`, section 3 | Lists a sensor pod reservation | Says that the optional sensor module is not modelled | `PART_REGISTER.csv`; the QR-02 README lists the module as optional |
| REV6-N-06 | DA-04 `REV6_JOINT_FRAME_REGISTER.csv`, CH09 | Origin (−215, 270, 72) mm, the rear left wheel | (0, 270, 72) mm | Midpoint of the wheel centres (±215, 270, 72) measured in the STEP |
| REV6-N-06 | DA-04 `REV6_JOINT_FRAME_REGISTER.csv`, CH10 | Origin (215, −270, 72) mm, the front right wheel | (0, −270, 72) mm | Midpoint of the wheel centres (±215, −270, 72) measured in the STEP |

Both specifications also now list the internal tray, which the models contain.

"Front" and "rear" above follow the frame stated in the specifications. The midpoints are the same whichever end is the front.

## Dispositions

A finding becomes Fixed only when its correction is merged with evidence. Critical and High findings then stay Fixed until a qualified independent mechanical reviewer, who did not make the correction, records a check. That role is open.

| Finding | Severity | Disposition | What is left |
|---|---|---|---|
| REV6-N-06 | Low | Corrected here | Merge. Recheck if REV6-N-01 moves the wheels |
| REV6-Q-04 | Medium | Partly corrected here: the joint register is one connected chain | A hip carrier in the CAD and part register, after decision 5 |
| REV6-Q-06 | Low | Partly corrected here: the QR-02 specification matches its model | CAD: feet, trays and QR-04 sensor pod. Needs REV6-V-02 first, and no owner decision |
| REV6-Q-05 | Low | Open, ready to correct | CAD, all four assemblies. Needs REV6-V-02 first, and no owner decision |
| REV6-V-02 | Low | Open, next step | Rebuild the unchanged models with CadQuery 2.8.0 and compare the geometry with the submitted STEP |
| REV6-Q-01 | High | Open, waits for decision 1 | Relabel all four legs in every file at once. The CIB-16 load schedule edit goes under ROB-MECH-054 |
| REV6-N-01 | High | Open, waits for decision 1 | Turn the DA-04 base and torso |
| REV6-N-02 | Medium | Open, waits for decision 1 | Turn the DA-01 base and confirm the enclosure |
| REV6-V-03 | Medium | Open, waits for decision 1 | Written confirmation of each frame, or the Rev3 native files |
| REV6-Q-02 | High | Open, waits for decision 2 | Align the right-side HFE and KFE axes |
| REV6-A-02 | High | Open, waits for decision 2 | Align the right-arm axes, shoulder yaw included |
| REV6-A-01 | High | Open, waits for decisions 2 and 3 | Align all four wrist axes |
| REV6-N-04 | High | Open, waits for decision 4 | Link lengths, joint order and part names |
| REV6-N-05 | Medium | Open, waits for decision 4 | Shoulder spacing |
| REV6-N-03 | High | Open, waits for decisions 1, 4 and 8 | Shoulder mounts and torso support. Their size follows from the body orientation and the shoulder positions |
| REV6-I-04 | High | Open, waits for decision 5 | Hip datums, openings and mounts |
| REV6-Q-03 | Medium | Open, waits for decision 5 | Hip joint spacing. Final check needs REV6-I-06 |
| REV6-I-05 | Medium | Open, waits for decision 6 | Limits also need the actuator and clearance data |
| REV6-I-06 | High | Blocked by input | Actuators, gearboxes, materials and load cases |
| REV6-V-04 | Medium | Blocked by input | Motion, strength and thermal checks, after REV6-I-04 to REV6-I-06 |

Decision numbers are those in the owner's comment of 31 December 2026 on [issue 100](https://github.com/KritvaOS/kritva-mechanical/issues/100): 1 robot front, 2 joint signs, 3 wrist motion, 4 DA-04 arm dimensions, 5 quadruped legs, 6 zero pose, 8 DA-01 overall width. Decision 7 is the CIB-16 application and belongs to ROB-MECH-054. No option is selected here.

## Calculated for the next steps, not applied

These follow from the model dimensions at the reference commit.

- **REV6-Q-05.** The holes sit at 0.57 R on both flange axes, or 0.806 R from the centre, where R is the joint envelope radius. With a hole radius of 0.075 R they reach 0.881 R, beyond the 0.84 R flange edge. Centring them between the 0.25 R bore and the edge puts them at 0.545 R, with 0.22 R of material on each side. The pattern stays a visual placeholder.
- **REV6-Q-06.** The smallest moves are: QR-02 foot pads down 1 mm, QR-02 tray up 3.5 mm, QR-04 tray up 3 mm, QR-04 sensor pod down 4.5 mm. The overall heights would become 477.5 mm on QR-02 and 815 mm on QR-04. Neither has a height target.
- **REV6-Q-03.** The hip motor cases stop overlapping in height when the HAA and HFE centres are at least 35.52 mm apart on QR-02 and 36.26 mm on QR-04. Both are 30 mm now.
- **REV6-N-05.** The DA-04 targets cannot all hold with the arms straight out: 600 mm shoulder spacing plus two 450 mm reaches is 1,500 mm, against a 1,200 mm overall width.
- **DA-01 width.** 210 mm shoulder spacing plus two 350 mm reaches is 910 mm. A 700 mm width at the same spacing leaves 245 mm of reach per arm.

## Evidence

- [check_registers.py](check_registers.py): 8 of 11 checks fail at the reference commit ([log 01](logs/01_check_registers_before.log)), and all 11 pass on the corrected files ([log 02](logs/02_check_registers_after.log)).
- `registers_vs_step.py` rerun on the corrected registers ([log 03](logs/03_registers_vs_step_after.log)). It reads the 28 December STEP measurements in `../../logs/data`. The sign and axis differences are still there, as listed above.
- The five validation scripts were not all rerun, because no model changed. `source_vs_step.py`, `registers_vs_step.py` and `mech_numbers.py` were rerun at the reference commit to confirm the findings. `step_check.py` and `connectivity.py` need CadQuery and were not run.
