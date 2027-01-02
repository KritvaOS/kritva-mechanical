# Rev6 mechanical validation report

Assessed commit: `bbdd5d5a00cecaea3620e51b7b7da0957f25029d` (PR 95, still its head on 28 Dec 2026)
Date: 28 December 2026
Prepared by: Claude, as validator only
Status: for engineering review. This is not programme approval, engineering sign-off or authorization for physical work.

> **Edited 29 December 2026.** Finding labels now separate confirmed design defects, suspected defects, confirmed missing inputs and validation limitations. Results and measurements are unchanged. Checks M-01 and M-02 and input 1 record the position on 28 December, when D-003 barred the rebuild. D-244 has since taken effect. The rebuild has not been run. File paths omit the `repo/` prefix that they had at the assessed commit.

## 1. Result

The four STEP files are sound, but none of the four assemblies passes its design checks. The rebuild from source is BLOCKED because program decision D-003 still bars generating Kritva CAD.

| PASS | FAIL | BLOCKED | NOT RUN |
|---:|---:|---:|---:|
| 37 | 23 | 28 | 4 |

These counts cover 23 checks on each of four assemblies, 92 results in total.

Claude also wrote the 27 December findings report, so this validation is not independent of that author. The checks here use new scripts and, where they could be run, the pinned tools. A named, qualified person still needs to verify the findings. After a correction, a Critical or High finding can be marked Fixed. It can’t be marked Verified until that person records an independent check.

## 2. Checks

| ID | Check | DA-01 | DA-04 | QR-02 | QR-04 | Result and evidence | Log |
|---|---|---|---|---|---|---|---|
| M-01 | Rebuild the CAD from source | BLOCKED | BLOCKED | BLOCKED | BLOCKED | Program decision D-003 bars generating Kritva CAD. The owner has not recorded an exception. | — |
| M-02 | Compare rebuilt geometry with the submitted STEP | BLOCKED | BLOCKED | BLOCKED | BLOCKED | Depends on M-01. M-03 is a partial, geometry-free substitute and does not close this check. | — |
| M-03 | Source parameters match the submitted STEP (paper comparison) | PASS | PASS | PASS | PASS | `model.py` was run against a recording stub, so no CAD geometry was made. Every part name, bounding box (0.02 mm) and volume (0.01%) matches. | `11_source_vs_step_*` |
| M-04 | Shapes are non-null, valid and closed; solid counts and units | PASS | PASS | PASS | PASS | 44, 65, 78 and 75 solids. Units are millimetres. Schema is AP214. | `10_step_check_*` |
| M-05 | Bounding box and volume match `CAD_EXPORT_VALIDATION.csv` | PASS | PASS | PASS | PASS | All four agree to the precision recorded. | `10_step_check_*` |
| M-06 | STEP re-import in a second tool | PASS | PASS | PASS | PASS | FreeCAD 26.3 gives the same counts, bounds and volumes, and every solid passes its geometry check. | `14_freecad_step` |
| M-07 | STL mesh agrees with the STEP | PASS | PASS | PASS | PASS | Bounds agree within 0.03 mm and volume within 0.01%. | `10_step_check_*` |
| M-08 | STEP part names match the part register | PASS | PASS | PASS | PASS | No missing, extra or repeated names. | `10_step_check_*` |
| M-09 | Generated envelope matches the concept’s own specification, section 2 | PASS | PASS | PASS | PASS | Bounds agree. This does not mean the concept targets are met. | `10_step_check_*` |
| M-10 | Main dimensions match the concept targets, with X forward and Y left | FAIL | FAIL | PASS | PASS | The DA-01 base (N-02) and the DA-04 base and torso (N-01) are turned 90°, and both arm spans are over target. QR-02 and QR-04 body and plan envelope match. | `15_mech_numbers` |
| M-11 | Joint origins in the register match the CAD | PASS | FAIL | PASS | PASS | DA-04: the eight arm joints match, but the two drive rows point at one wheel each, at opposite corners (N-06). | `12_registers_*` |
| M-12 | Joint axis directions in the register match the CAD | FAIL | FAIL | FAIL | FAIL | See section 4. | `12_registers_*` |
| M-13 | Joint labels match their position | PASS | PASS | FAIL | FAIL | All four leg labels are wrong on both quadrupeds (Q-01). | `12_registers_*` |
| M-14 | Joint chain is complete and part names agree with it | PASS | FAIL | FAIL | FAIL | DA-04: the CAD calls the shoulder-to-elbow link the forearm (N-04). QR-02 and QR-04: `HIP_CARRIER` is never defined (Q-04). | `12_registers_*` |
| M-15 | Mounting geometry exists at the main interfaces | FAIL | FAIL | FAIL | FAIL | DA-01 and DA-04: the arms do not touch the body (N-03). QR-02 and QR-04: hips sit inside a solid body with no openings or mounts (I-04). | `13_connectivity_*` |
| M-16 | Motor cases do not intersect in the static pose | PASS | FAIL | FAIL | FAIL | DA-04 elbow and wrist (N-04). QR-02 and QR-04 hips (Q-03). | `10_step_check_*` |
| M-17 | Output flange hole pattern is usable | FAIL | FAIL | FAIL | FAIL | All 152 holes break the flange edge (Q-05). | `15_mech_numbers` |
| M-18 | Actuator, gearbox and joint interfaces against specifications | BLOCKED | BLOCKED | BLOCKED | BLOCKED | No actuator or gearbox is selected and no interface drawing exists (I-06). | — |
| M-19 | Fastener access | BLOCKED | BLOCKED | BLOCKED | BLOCKED | Every fastener entry in the interface registers is TBD. | — |
| M-20 | Harness routing | BLOCKED | BLOCKED | BLOCKED | BLOCKED | Connector, wire gauge, length, bend radius, twist and strain relief are all TBD. | — |
| M-21 | Serviceability | BLOCKED | BLOCKED | BLOCKED | BLOCKED | Every service-access entry is TBD, and there are no access features to review. | — |
| M-22 | Clearance through the range of motion | BLOCKED | BLOCKED | BLOCKED | BLOCKED | Joint limits are `TBD_OWNER` on all 40 register rows and the zero pose is provisional (I-05). | — |
| M-23 | Structural, fatigue, torque, thermal, safety and manufacturing checks | NOT RUN | NOT RUN | NOT RUN | NOT RUN | Outside this assignment without loads, materials and calculations. No claim is made. | — |

## 3. Submitted geometry

| Assembly | Solids | X × Y × Z (mm) | Volume (mm³) | STEP SHA-256 |
|---|---:|---|---:|---|
| DA-01 | 44 | 300 × 910 × 400 | 12,903,293.9 | `184ae1e58ad4cc67de4d96fa3bce75bd49b607a7340bc7ee1ddc5d9798e25a60` |
| DA-04 | 65 | 574 × 1320 × 1200 | 122,808,118.9 | `b201ca0abbeb52a5553de6960b3e822c60e42e04ab3c220ec8656871889a7485` |
| QR-02 | 78 | 520 × 480 × 476.5 | 25,909,782.4 | `6767e9a328a517c0cf491665730bba2c0ea6e98ed28a8fa0194919142bead810` |
| QR-04 | 75 | 620 × 520 × 819.5 | 45,324,341.3 | `cf710655fd5b7ca07c5312d2ab9c11263cc5c3f2a9e53036b1bfd7eedbb0cc54` |

Volume is the sum of the solids, including reference envelopes and overlaps. It must not be used to estimate mass.

STEP files carry an export timestamp, so a rebuilt file won’t have the same hash even if the geometry is identical. A future rebuild should be compared by geometry.

## 4. Joint axes and labels

| Joints | Register axis | CAD output shaft | Result |
|---|---|---|---|
| DA-01 and DA-04, shoulder yaw, both sides | +Z | +Z | Agree |
| DA-01 left elbow; DA-04 left shoulder pitch and elbow | +X | +X | Agree |
| DA-01 right elbow; DA-04 right shoulder pitch and elbow | −X | +X | Opposite sign |
| DA-01 and DA-04, left wrist | +X | +Y | Different axis |
| DA-01 and DA-04, right wrist | −X | +Y | Different axis |
| QR-02 and QR-04, all HAA | +X | +X | Agree |
| QR-02 and QR-04, left-side HFE and KFE | +Y | +Y | Agree |
| QR-02 and QR-04, right-side HFE and KFE | −Y | +Y | Opposite sign |

The CAD direction here is the side on which the output shaft sits. The files define no positive rotation in the CAD, so the opposite signs show a disagreement, not which file is right. The wrists are different: the CAD axis runs along the arm, which can’t give the wrist pitch that the specification names.

**FL_HAA.** The label is on a rear hip in both quadrupeds. It is part of a wider fault: all four leg labels are wrong if +X is the front, as both specifications state.

| Label | QR-02 hip (X, Y) mm | QR-04 hip (X, Y) mm | Actual position |
|---|---|---|---|
| FL | −140, +100 | −170, +100 | Rear left |
| FR | +140, +100 | +170, +100 | Front left |
| RL | −140, −100 | −170, −100 | Rear right |
| RR | +140, −100 | +170, −100 | Front right |

## 5. Dimensions against concept targets

The targets are printed on the concept sheets and recorded in each README. They are not approved requirements.

| Item | Target | CAD | Result |
|---|---|---|---|
| DA-01 base, width × depth | 300 × 250 mm | 250 × 300 mm | Turned 90° (N-02) |
| DA-01 overall width | 700 mm | 910 mm | 210 mm over; disclosed by the author |
| DA-04 base, width × length | 500 × 600 mm | 600 × 500 mm | Turned 90° (N-01) |
| DA-04 torso width | 400 mm | 250 mm | Turned 90° (N-01) |
| DA-04 shoulder to shoulder | 600 mm | 400 mm | 200 mm under (N-05) |
| DA-04 overall width | 1,200 mm | 1,320 mm | 120 mm over; disclosed by the author |
| QR-02 body and plan envelope | 350 × 260 × 250; 520 × 480 mm | Same | Match |
| QR-04 body and plan envelope | 450 × 280 × 320; 620 × 520 mm | Same | Match |

Width is measured along Y and length or depth along X, because the specifications state X forward and Y left.

## 6. Findings

- **REV6-Q-01** (High, confirmed design defect): All four legs carry the wrong label.
- **REV6-Q-02** (High, confirmed design defect): Right-side HFE and KFE directions differ between the CAD and the register.
- **REV6-I-04** (High, confirmed missing input): The body has no hip openings or mounts.
- **REV6-I-06** (High, confirmed missing input): Actuators, loads and materials are not selected.
- **REV6-A-01** (High, confirmed design defect): Wrist axes differ between the CAD and the register.
- **REV6-A-02** (High, confirmed design defect): Right-arm joint signs differ between the CAD and the register.
- **REV6-N-01** (High, confirmed design defect): The DA-04 base and torso are turned 90°.
- **REV6-N-03** (High, confirmed design defect): The arms are not attached to the body.
- **REV6-N-04** (High, confirmed design defect): The DA-04 elbow and wrist are only 20 mm apart.
- **REV6-Q-03** (Medium, confirmed design defect): Hip motor cases intersect.
- **REV6-Q-04** (Medium, confirmed design defect): The hip carrier is missing and the joint chain is broken.
- **REV6-I-05** (Medium, confirmed missing input): Zero pose and joint limits are undefined.
- **REV6-V-03** (Medium, validation limitation): The Rev3 native models are not available.
- **REV6-V-04** (Medium, validation limitation): Only the static pose was assessed.
- **REV6-N-02** (Medium, confirmed design defect): The DA-01 base is turned 90°.
- **REV6-N-05** (Medium, confirmed design defect): DA-04 shoulder spacing is 400 mm, not the 600 mm target.
- **REV6-Q-05** (Low, confirmed design defect): Flange holes break through the flange edge.
- **REV6-Q-06** (Low, confirmed design defect): Small envelope errors.
- **REV6-V-02** (Low, validation limitation): The CAD was not rebuilt.
- **REV6-N-06** (Low, confirmed design defect): DA-04 drive origins are at opposite corners.

Full details are in `DEFECT_REGISTER.md`.

## 7. Limits

- The CAD was not rebuilt. The paper comparison shows that the source and the STEP describe the same shapes, but not that the build script runs.
- The static overlap check doesn’t close task ROB-MECH-026, which is on hold.
- One static pose was checked. There is no evidence on motion, strength, torque, heat, safety or manufacturing.
- The joint parts are scaled placeholders, so overlaps between parts of the same joint were not counted as defects.

## 8. Inputs needed

1. A recorded decision by the programme owner on whether the validation rebuild may run under D-003.
2. Confirmation of the physical front of each robot, and one joint sign convention.
3. Zero pose and joint limits for all 40 joint rows.
4. Selected actuators and gearboxes with interface drawings.
5. Fastener, harness and service-access definitions.
6. Load cases and materials.
