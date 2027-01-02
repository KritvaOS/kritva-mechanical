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

### Arm models (DA-01 and DA-04)

| Finding | Before | After | Basis |
|---|---|---|---|
| REV6-N-01 | DA-04 base 500 mm (X) by 600 mm (Y), torso 400 by 250 mm | Base 600 by 500 mm, torso 250 by 400 mm. Deck and torso base plate turn with them | Decision 1; DA-04 README, base 500 mm wide by 600 mm long, torso 400 mm wide |
| REV6-N-01 | Wheels at (±215, ±270) mm, drive ends at (±215, ±240), drive bays at (0, ±205) | (±265, ±220), (±265, ±190), (0, ±155) | Each keeps its distance from the chassis end and side. The wheel axes stay left to right |
| REV6-N-06 | Drive origins (0, ±270, 72) mm after pull request 104 | (0, ±220, 72) mm | Midpoint of the moved wheel centres |
| REV6-N-02 | DA-01 base 300 mm (X) by 250 mm (Y) | 250 by 300 mm | Decision 1; DA-01 README, base 300 mm wide by 250 mm deep |
| REV6-N-02 | DA-01 enclosure 240 by 190 mm, cover 230 by 180 mm, electronics reservation 150 by 100 mm | 190 by 240, 180 by 230, 100 by 150 mm | The enclosure was drawn with an even 30 mm margin to the base, so it turns with it |
| REV6-A-02 | Register axis −X on the right elbow and wrist (DA-01) and on the right shoulder pitch, elbow and wrist (DA-04) | +X, the same as the left arm | Decision 2 |
| REV6-Q-05 (DA-01 and DA-04) | Flange holes reaching 1.049 times the flange radius | 0.738 times the flange radius | As for the quadrupeds |
| REV6-N-03 (part) | DA-04 torso base plate 54 mm above the deck; DA-01 mast 65 mm above the cover | New placeholder `DA04-007_TORSO_SUPPORT`, 205 by 330 by 54 mm; the mast reaches the cover | They fill the measured gaps. Section, material, fasteners and strength are TBD. The torso support sits under the torso and does not provide a shoulder mounting interface |

Overall length changes from 300 to 250 mm on DA-01 and from 574 to 674 mm on DA-04. Width and height are unchanged. Every changed part and register field is listed in [changes_DA-01.csv](logs/arms/changes_DA-01.csv) and [changes_DA-04.csv](logs/arms/changes_DA-04.csv).

Points for the reviewer:

- The DA-04 wheel track, wheelbase and wheel overhang are explained in [DA-01 and DA-04 items from the owner review](#da-01-and-da-04-items-from-the-owner-review).
- For DA-01 the same record quotes 250 mm, which matches the turned base.
- With one axis direction for both arms, a right wrist that rolls would have its output shaft on the opposite side from its positive axis. Issue 97 asks for mirrored right wrists. Both points belong to decision 3.

## Geometric connectivity is not a mechanical mount

`connectivity.py` counts solids whose surfaces touch or overlap within 0.01 mm. It checks geometric contact only. It does not check mating faces, fasteners, a defined mounting interface or a load path.

In QR-02 and QR-04 each leg joins the body only because solids overlap: the thighs start inside the solid body (REV6-I-04), the hip motor cases overlap each other (REV6-Q-03), and no hip carrier is modelled (REV6-Q-04). No leg-to-body mounting interface or load path is modelled, so "one connected group" must not be read as a validated attachment. REV6-Q-03, REV6-Q-04 and REV6-I-04 stay open, and this change moves no leg or body geometry to close them.

The corrected orientation (+X front, +Y left), the joint register corrections and the corrected flange-hole pattern are kept as they are.

## DA-01 and DA-04 items from the owner review

Added 2 January 2027 in answer to the owner's review of pull request 106. No geometry changes here. Mounting geometry, actuator data and stability inputs do not exist yet, so none is invented; the affected findings stay open.

### DA-01: three connected groups

`connectivity.py` finds three groups: the left arm (16 solids), the right arm (16 solids) and the base, enclosure, cover, mast and camera (5 solids). Each upper arm is 42.0 mm from `DA01-003_TOP_COVER` ([log](logs/arms/connectivity_DA-01.log)). No shoulder mount is modelled. Disposition: **open, not resolved in this pull request**. A mount needs the shoulder position and overall width (decision 8) and actuator mounting datums (REV6-I-06). AC-053-04 asks for one connected assembly for DA-01, so it is **not met**. Closing the gap with a block would make the check pass without a mount, which is why it is not done.

### DA-04: shoulders attached by overlap

DA-04 is one connected group, but the arms join the torso only by overlapping it. The shoulder yaw centres are at Y = ±200 mm, on the side faces of the 400 mm wide torso, so half of each joint sits inside the torso. Per side, the torso overlaps the shoulder yaw gearcase by 28,438.9 mm³, the output flange by 4,904.6 mm³ and the bearing cartridge by 2,987.3 mm³ ([log](logs/arms/step_check_DA-04.log)). There is no shoulder mounting interface, fastener or load path. Disposition: **open** under REV6-N-03, after decision 4 (DA-04 arm layout and shoulder spacing) and REV6-I-06. The one-group result is geometric contact, not an attachment.

### Wrist joint axes (four rows)

`registers_vs_step.py` reports DIFFERENT AXIS for DA-01 `L_WRIST` and `R_WRIST` (CH03, CH06) and DA-04 `L_WRIST_PITCH` and `R_WRIST_PITCH` (CH04, CH08) ([DA-01](logs/arms/registers_vs_step_DA-01.log), [DA-04](logs/arms/registers_vs_step_DA-04.log)). The registers give +X, a pitch axis, which agrees with the channel names and with the concept READMEs (DA-04 wrist: pitch; DA-01: "rotation / pitch" on the concept sheet, pitch on the cross-section). The CAD output shafts point along the arm, +Y, which is a roll. No sign is opposite. The axes are not changed here because decision 3 (wrist pitch or roll) is open and issue 97 asks for mirrored right wrists, which decision 2 does not give. REV6-A-01 stays **open**. If decision 3 chooses mirrored wrists, the right-wrist register axes set to +X under decision 2 must be revisited.

### DA-04 wheel track: design basis

| Quantity | Submitted model | This pull request | Source |
|---|---|---|---|
| Base, X by Y | 500 by 600 mm | 600 by 500 mm | DA-04 README: 500 mm wide by 600 mm long (CONCEPT_TARGET); decision 1 puts the length along X |
| Wheel centres | (±215, ±270) mm | (±265, ±220) mm | Insets kept from the submitted model: 35 mm from the chassis end, 30 mm from the chassis side |
| Track (Y) | 540 mm | 440 mm | 500 − 2 × 30 mm |
| Wheelbase (X) | 430 mm | 530 mm | 600 − 2 × 35 mm |

The 540 mm track was a consequence of the base being turned 90° (REV6-N-01), not a design value. The 440 mm track follows from the 500 mm base width in the README and the submitted wheel insets. No drive, wheel or stability requirement sets the track: the insets, the 144 mm wheel diameter and the 42 mm width are unsourced placeholders ("assumptions / TBD"). The narrower track reduces side support and the longer wheelbase increases fore-aft support. Stability was **not assessed**: it needs the mass, centre of mass and wheel data that REV6-I-06 and REV6-V-04 wait for.

### DA-04 wheel overhang

With 72 mm radius wheels centred at X = ±265 mm, the wheels reach X = ±337 mm, 37 mm beyond each end of the 600 mm base, as they did before the turn (then ±287 mm against a ±250 mm base). The overall length is therefore 674 mm, not 600 mm; the submitted configuration quotes 610 mm for the Rev3 view, with its axis not established. Side to side the wheels span Y = 199 to 241 mm, inside the ±250 mm chassis, and each wheel envelope overlaps the chassis block by 214,305.5 mm³ ([log](logs/arms/step_check_DA-04.log)): no wheel opening, axle or wheel mount is modelled.

Implications, for when the drive is defined (interface DA-04-IF-01, TBD): the wheels are the first contact at the front and rear; clearance, doorway and footprint checks must use 674 mm, not 600 mm; the 600 mm base target is met by the chassis but not by the overall length; and the wheel-to-chassis load path is not modelled. None of this is a stability or strength result. The track, wheelbase and overhang are documented geometry; stability is not assessed and owner review of them is pending.

## Dispositions

A finding becomes Fixed only when its correction is merged with evidence. Critical and High findings then stay Fixed until a qualified independent mechanical reviewer, who did not make the correction, records a check. That role is open.

| Finding | Severity | Disposition | What is left |
|---|---|---|---|
| REV6-N-06 | Low | Corrected | Merge |
| REV6-Q-04 | Medium | Open. Only the register parent names are corrected here, so the joint register is one connected chain; no hip carrier exists in the CAD or the part register | A hip carrier in the CAD and part register, after decision 5 |
| REV6-Q-06 | Low | Corrected | Merge |
| REV6-Q-05 | Low | Corrected on all four assemblies | Merge. The real actuator interface replaces the pattern later |
| REV6-V-02 | Low | Done: all four unchanged models rebuild to the submitted geometry | Merge of the evidence |
| REV6-Q-01 | High | Corrected. Not Verified | Merge, then the independent check. The CIB-16 load schedule needs no edit |
| REV6-N-01 | High | Corrected. Not Verified | Merge, then the independent check. Track, wheelbase and overhang follow from the turn; stability not assessed |
| REV6-N-02 | Medium | Corrected | Merge. The owner confirms the enclosure orientation in the review |
| REV6-V-03 | Medium | Frame of all four robots confirmed by the owner (decision 1) | Merge of this record. The Rev3 native files are still not available |
| REV6-Q-02 | High | Corrected. Not Verified | Merge, then the independent check |
| REV6-A-02 | High | Corrected. Not Verified | Merge, then the independent check. Shoulder yaw already pointed the same way on both arms |
| REV6-A-01 | High | Open, waits for decision 3 | Align all four wrist axes. The CAD wrists turn about the arm (+Y, roll); the registers and channel names give pitch about +X |
| REV6-N-04 | High | Open, waits for decision 4 | Link lengths, joint order and part names |
| REV6-N-05 | Medium | Open, waits for decision 4 | Shoulder spacing |
| REV6-N-03 | High | Open, waits for decisions 4 and 8. Placeholders only: the DA-04 torso support and the longer DA-01 mast fill measured gaps. The torso support does not resolve the shoulder mounting interface | Shoulder mounts on both, and a torso support with section, material and fasteners. The DA-01 arms are separate connected groups, 42 mm clear of the cover. The DA-04 shoulders only overlap the torso |
| REV6-I-04 | High | Open, waits for decision 5 | Hip datums, hip openings and leg-to-body mounts. The thighs still start inside the body |
| REV6-Q-03 | Medium | Open, waits for decision 5 | Hip joint spacing: the hip motor cases still overlap. Final check needs REV6-I-06 |
| REV6-I-05 | Medium | Open, waits for decision 6 | Limits also need the actuator and clearance data |
| REV6-I-06 | High | Blocked by input | Actuators, gearboxes, materials and load cases |
| REV6-V-04 | Medium | Blocked by input | Motion, strength and thermal checks, after REV6-I-04 to REV6-I-06 |

Decisions still open: 3 wrist motion, 4 DA-04 arm dimensions, 5 quadruped legs, 6 zero pose, 8 DA-01 overall width. Decision 7 is the CIB-16 application and belongs to ROB-MECH-054.

## Calculated for the next steps, not applied

These follow from the model dimensions.

- **REV6-Q-03.** The hip motor cases stop overlapping in height when the HAA and HFE centres are at least 35.52 mm apart on QR-02 and 36.26 mm on QR-04. Both are 30 mm now.
- **REV6-N-05.** The DA-04 targets cannot all hold with the arms straight out: 600 mm shoulder spacing plus two 450 mm reaches is 1,500 mm, against a 1,200 mm overall width.
- **DA-01 width.** 210 mm shoulder spacing plus two 350 mm reaches is 910 mm. A 700 mm width at the same spacing leaves 245 mm of reach per arm.

## Evidence

Tools are listed in [TOOLCHAIN.txt](TOOLCHAIN.txt). The scripts in [scripts](scripts) are new. The others are the unchanged ones in `../../logs/scripts`.

| Step | Result | Logs |
|---|---|---|
| Register checks (`check_registers.py`), first version | 8 of 11 fail at the reference commit, all 11 pass after pull request 104 | [before](logs/01_check_registers_before.log), [after](logs/02_check_registers_after.log), [signs then](logs/03_registers_vs_step_after.log) |
| Baseline rebuild (REV6-V-02), before any model changed | All 262 parts of the four assemblies have the same geometry as the submitted STEP: no difference in bounding box, centre or volume, and none above rounding error when the shapes are subtracted | [rebuild](logs/rebuild) |
| QR-02 and QR-04, corrected | All solids valid. Source and STEP agree. 24 of 24 joints agree in axis and sign, and every label matches its position. One connected group each, from overlapping solids only: not a mount or load path (see above). 0 of 96 holes break a flange edge. FreeCAD re-import gives the same counts and sizes | [quadrupeds](logs/quadrupeds) |
| DA-01 and DA-04, corrected | All solids valid. Source and STEP agree. 10 of 14 arm joints agree in axis and sign, none has an opposite sign, and the 4 wrists still differ in axis. DA-04 is one connected group only because the shoulders overlap the torso and the wheels overlap the chassis, which is not a mount. DA-01 is three because its arms have no mounts (AC-053-04 not met). 0 of 56 holes break a flange edge. FreeCAD re-import gives the same counts and sizes | [arms](logs/arms) |
| Register checks (`check_registers.py`), extended with leg positions and left and right axes | 12 of 17 fail at the reference commit, all 17 pass now. These test the registers themselves (joint chains, link names, leg quadrants, equal left and right axes, DA-04 drive origins against the measured wheel centres). They do not compare joint axes with the STEP | [now](logs/arms/check_registers.log) |

Two separate results for the arms, not to be combined: the register checks pass 17 of 17, while the register-versus-STEP comparison (`registers_vs_step.py`) has **10 of 14 arm joints agreeing** in axis and sign and **four wrists differing in axis** (REV6-A-01, open until decision 3). The 17 of 17 result does not cover the wrist axes in the CAD.

[data](data) holds the `step_check.py` measurements of the four corrected models.

One new observation, not a registered finding: section 3 of the DA-04 specification lists battery and electronics reservation volumes, and the model has none.

In both quadrupeds the hip motor cases still overlap (REV6-Q-03) and the thighs still start inside a solid body (REV6-I-04). The single connected group is no proof of a mount: the legs only touch because they overlap the body.
