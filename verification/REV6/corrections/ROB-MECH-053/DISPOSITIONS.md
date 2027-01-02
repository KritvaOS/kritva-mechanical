# ROB-MECH-053: dispositions of the Rev6 mechanical findings

Status: preliminary, unvalidated design data. NOT FOR FABRICATION, POWER-UP OR CONNECTION.
Date: 31 December 2026
Prepared by: Claude, who also prepared the findings and made these corrections. This is not an independent check.
Reference commit: `b5428f58c01bf71f08e3549790ac47fbe9d33349` (pull request 95), named by the owner as a reference for the corrections only. The reference package at `b5428f58c01bf71f08e3549790ac47fbe9d33349` is now included in main through pull request 95 (merge commit `102ac2b22ccfa454eeeed7f722f8dc91216c0540`, 2 January 2027). It remains a preliminary, unvalidated design reference. Its merge does not constitute design approval, finding closure or authorization for physical work.

All 20 findings assigned to ROB-MECH-053 were compared again with the files at the reference commit, and each one still holds. Contacts, overlaps and STEP dimensions were not measured again: they come from the 28 December logs, and the four STEP files still have the hashes recorded there. Severity and wording stay as in [DEFECT_REGISTER.md](../../DEFECT_REGISTER.md), and that file is not edited here.

## Owner decisions applied

Both were given in chat on 31 December 2026 ("Yes to all three"), in answer to questions that made these suggestions. Decision numbers are those in the owner's comment on [issue 100](https://github.com/KritvaOS/kritva-mechanical/issues/100).

- **Decision 1, robot front:** +X is the front of DA-01, DA-04, QR-02 and QR-04, as D-192 states. Left is +Y.
- **Decision 2, joint signs:** joint axes point the same way on the left and right sides. The cost is that mirrored arm poses need opposite commands on the two arms.

The other decisions in that comment stay open, and no option is selected here.

## Corrections

### Registers and specification text (pull request 104)

| Finding | File | Before | After | Basis |
|---|---|---|---|---|
| REV6-Q-04 (part) | QR-02 and QR-04 `REV6_JOINT_FRAME_REGISTER.csv`, HFE rows (8) | Parent link `HIP_CARRIER`, which no row defines | `FL_HIP_CARRIER`, `FR_HIP_CARRIER`, `RL_HIP_CARRIER`, `RR_HIP_CARRIER` | The child link names in the HAA rows of the same file |
| REV6-Q-04 (part) | QR-02 and QR-04 `REV6_DESIGN_SPEC.md`, section 3 | Lists hip carriers as contents | Lists the hip joint envelopes that exist, and says that the carriers are not modelled | `PART_REGISTER.csv` |
| REV6-Q-06 (part) | QR-02 `REV6_DESIGN_SPEC.md`, section 3 | Lists a sensor pod reservation | Says that the optional sensor module is not modelled | `PART_REGISTER.csv`; the QR-02 README lists the module as optional |
| REV6-N-06 | DA-04 `REV6_JOINT_FRAME_REGISTER.csv`, CH09 | Origin (−215, 270, 72) mm, the rear left wheel | (0, 270, 72) mm | Midpoint of the wheel centres (±215, 270, 72) measured in the STEP |
| REV6-N-06 | DA-04 `REV6_JOINT_FRAME_REGISTER.csv`, CH10 | Origin (215, −270, 72) mm, the front right wheel | (0, −270, 72) mm | Midpoint of the wheel centres (±215, −270, 72) measured in the STEP |

Both specifications also now list the internal tray, which the models contain.

"Front" and "rear" above follow the frame stated in the specifications. The midpoints are the same whichever end is the front.

### Quadruped models (QR-02 and QR-04)

| Finding | Before | After | Basis |
|---|---|---|---|
| REV6-Q-01 | FL rear left, FR front left, RL rear right, RR front right | FL front left, FR front right, RL rear left, RR rear right | Decision 1 |
| REV6-Q-02 | Register axis −Y for HFE and KFE on the right side, against +Y in the CAD | +Y on all four legs | Decision 2 |
| REV6-Q-05 (QR-02 and QR-04) | Flange holes 0.806 R from the centre, reaching 1.049 times the flange radius | 0.545 R from the centre, reaching 0.738 times the flange radius | Centred between the bore (0.25 R) and the edge (0.84 R). Still a visual placeholder |
| REV6-Q-06 | QR-02 pads 1 mm above the ground plane; trays 3.5 mm (QR-02) and 3 mm (QR-04) below the body; QR-04 pod 4.5 mm above the body | Pads on the ground plane; tray bottoms level with the body bottom; pod on the body | Smallest move that closes each gap |

Overall height changes from 476.5 to 477.5 mm on QR-02 and from 819.5 to 815 mm on QR-04. Neither has a height target. Plan size is unchanged.

The leg names moved to the right positions, and each name kept its channel: CH01 to CH03 are FL, CH04 to CH06 FR, CH07 to CH09 RL and CH10 to CH12 RR. The channel maps, harness registers, part registers and the CIB-16 load schedule therefore already have the right text and do not change. What changes is where each channel's joint sits on the robot.

| Leg | HAA, HFE and KFE position on QR-02 (X, Y) mm | On QR-04 (X, Y) mm | Position |
|---|---|---|---|
| FL | (140, 100), (140, 100), (180, 140) | (170, 100), (170, 100), (225, 170) | Front left |
| FR | (140, −100), (140, −100), (180, −140) | (170, −100), (170, −100), (225, −170) | Front right |
| RL | (−140, 100), (−140, 100), (−180, 140) | (−170, 100), (−170, 100), (−225, 170) | Rear left |
| RR | (−140, −100), (−140, −100), (−180, −140) | (−170, −100), (−170, −100), (−225, −170) | Rear right |

Every changed part position, hole ratio and register field is listed in [changes_QR-02.csv](logs/quadrupeds/changes_QR-02.csv) and [changes_QR-04.csv](logs/quadrupeds/changes_QR-04.csv).

## Geometric connectivity is not a mechanical mount

`connectivity.py` counts solids whose surfaces touch or overlap within 0.01 mm. It checks geometric contact only. It does not check mating faces, fasteners, a defined mounting interface or a load path.

In QR-02 and QR-04 each leg joins the body only because solids overlap: the thighs start inside the solid body (REV6-I-04), the hip motor cases overlap each other (REV6-Q-03), and no hip carrier is modelled (REV6-Q-04). No leg-to-body mounting interface or load path is modelled, so "one connected group" must not be read as a validated attachment. REV6-Q-03, REV6-Q-04 and REV6-I-04 stay open, and this change moves no leg or body geometry to close them.

The corrected orientation (+X front, +Y left), the joint register corrections and the corrected flange-hole pattern are kept as they are.

## Dispositions

A finding becomes Fixed only when its correction is merged with evidence. Critical and High findings then stay Fixed until a qualified independent mechanical reviewer, who did not make the correction, records a check. That role is open.

| Finding | Severity | Disposition | What is left |
|---|---|---|---|
| REV6-N-06 | Low | Corrected here | Merge. Recheck if REV6-N-01 moves the wheels |
| REV6-Q-04 | Medium | Open. Only the register parent names are corrected here, so the joint register is one connected chain; no hip carrier exists in the CAD or the part register | A hip carrier in the CAD and part register, after decision 5 |
| REV6-Q-06 | Low | Corrected | Merge |
| REV6-Q-05 | Low | Corrected on QR-02 and QR-04 | DA-01 and DA-04 |
| REV6-V-02 | Low | Done: all four unchanged models rebuild to the submitted geometry | Merge of the evidence |
| REV6-Q-01 | High | Corrected. Not Verified | Merge, then the independent check. The CIB-16 load schedule needs no edit |
| REV6-N-01 | High | Open, ready to correct | Turn the DA-04 base and torso |
| REV6-N-02 | Medium | Open, ready to correct | Turn the DA-01 base and confirm the enclosure |
| REV6-V-03 | Medium | Frame of all four robots confirmed by the owner (decision 1) | Merge of this record. The Rev3 native files are still not available |
| REV6-Q-02 | High | Corrected. Not Verified | Merge, then the independent check |
| REV6-A-02 | High | Open, ready to correct | Align the right-arm axes. Shoulder yaw already points the same way on both arms |
| REV6-A-01 | High | Open, waits for decision 3 | Align all four wrist axes |
| REV6-N-04 | High | Open, waits for decision 4 | Link lengths, joint order and part names |
| REV6-N-05 | Medium | Open, waits for decision 4 | Shoulder spacing |
| REV6-N-03 | High | Open, waits for decisions 4 and 8 | Shoulder mounts and torso support. Their size follows from the body orientation and the shoulder positions |
| REV6-I-04 | High | Open, waits for decision 5 | Hip datums, hip openings and leg-to-body mounts. The thighs still start inside the body |
| REV6-Q-03 | Medium | Open, waits for decision 5 | Hip joint spacing: the hip motor cases still overlap. Final check needs REV6-I-06 |
| REV6-I-05 | Medium | Open, waits for decision 6 | Limits also need the actuator and clearance data |
| REV6-I-06 | High | Blocked by input | Actuators, gearboxes, materials and load cases |
| REV6-V-04 | Medium | Blocked by input | Motion, strength and thermal checks, after REV6-I-04 to REV6-I-06 |

Decisions still open: 3 wrist motion, 4 DA-04 arm dimensions, 5 quadruped legs, 6 zero pose, 8 DA-01 overall width. Decision 7 is the CIB-16 application and belongs to ROB-MECH-054.

## Calculated for the next steps, not applied

These follow from the model dimensions at the reference commit.

- **REV6-Q-03.** The hip motor cases stop overlapping in height when the HAA and HFE centres are at least 35.52 mm apart on QR-02 and 36.26 mm on QR-04. Both are 30 mm now.
- **REV6-N-05.** The DA-04 targets cannot all hold with the arms straight out: 600 mm shoulder spacing plus two 450 mm reaches is 1,500 mm, against a 1,200 mm overall width.
- **DA-01 width.** 210 mm shoulder spacing plus two 350 mm reaches is 910 mm. A 700 mm width at the same spacing leaves 245 mm of reach per arm.

## Evidence

Tools are listed in [TOOLCHAIN.txt](TOOLCHAIN.txt). The scripts in [scripts](scripts) are new. The others are the unchanged ones in `../../logs/scripts`.

| Step | Result | Logs |
|---|---|---|
| Register checks (`check_registers.py`) | 8 of 11 fail at the reference commit, all 11 pass after pull request 104 and on the corrected quadrupeds | [before](logs/01_check_registers_before.log), [after](logs/02_check_registers_after.log), [signs then](logs/03_registers_vs_step_after.log) |
| Baseline rebuild (REV6-V-02), before any model changed | All 262 parts of the four assemblies have the same geometry as the submitted STEP: no difference in bounding box, centre or volume, and none above rounding error when the shapes are subtracted | [rebuild](logs/rebuild) |
| QR-02 and QR-04, corrected | All solids valid. Source and STEP agree. 24 of 24 joints agree in axis and sign, and every label matches its position. One connected group each, from overlapping solids only: not a mount or load path (see above). 0 of 96 holes break a flange edge. FreeCAD re-import gives the same counts and sizes | [quadrupeds](logs/quadrupeds) |

In both quadrupeds the hip motor cases still overlap (REV6-Q-03) and the thighs still start inside a solid body (REV6-I-04). The single connected group is no proof of a mount: the legs only touch because they overlap the body.
