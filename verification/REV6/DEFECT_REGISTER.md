# Rev6 defect register

Assessed commit: `bbdd5d5a00cecaea3620e51b7b7da0957f25029d` (PR 95, still its head on 28 Dec 2026)
Date: 28 December 2026
Prepared by: Claude, as validator only
Status: for engineering review. This is not programme approval, engineering sign-off or authorization for physical work.

The register has 33 entries: the 23 reported findings, two entries for the DA-01 and DA-04 joint observations, and 8 findings that are new in this validation. No ID or severity has changed since the validation.

**Edited 29 December 2026.** Classification wording, the REV6-V-01 status text and the tracking column were revised. The dated updates on REV6-V-02 and REV6-N-07 were added. All other text in the findings is unchanged. File paths in this register omit the `repo/` prefix that they had at the assessed commit.

### Classification

- **Confirmed design defect:** the submitted design is wrong or contradicts itself, and this was reproduced from the files.
- **Suspected defect:** part of the evidence was reproduced, but whether it is a defect depends on information that is not available.
- **Confirmed missing input:** a requirement, decision or part of the design data is absent. The absence was reproduced from the files. It is not counted as a design defect.
- **Validation limitation:** a limit on what the validation could check. It says nothing about whether the design is right.

### Evidence basis

- **Reproduced:** the observation was reproduced from the files at the assessed commit. It does not mean that a qualified person has verified it.
- **Partly reproduced:** only part of the observation was reproduced. The entry says which part.
- **Historical:** the observation was right at its date and has since been superseded.

### Verification

Claude wrote the 27 December findings report and performed this validation, so the validation is not independent. After a correction, a Critical or High finding can be marked Fixed. It can’t be marked Verified until a suitably qualified person who did not make the correction records an independent check. For REV6-B-01 and REV6-B-02 that person is a qualified independent electrical reviewer. That role is not filled as of 29 December 2026.

Log paths are relative to this folder. Scripts are in `logs/scripts/`. Owners are given as roles.

| Classification | Critical | High | Medium | Low | Total |
|---|---:|---:|---:|---:|---:|
| Confirmed design defect | 2 | 7 | 8 | 5 | 22 |
| Suspected defect | 0 | 0 | 1 | 0 | 1 |
| Confirmed missing input | 0 | 4 | 2 | 0 | 6 |
| Validation limitation | 0 | 0 | 3 | 1 | 4 |
| All | 2 | 11 | 14 | 6 | 33 |

## Summary

| ID | Classification | Severity | Evidence basis | Finding | Status | Tracked in |
|---|---|---|---|---|---|---|
| REV6-B-01 | Confirmed design defect | Critical | Reproduced | Paired signal tracks overlap on the front copper | Open | CIB-16 board |
| REV6-B-02 | Confirmed design defect | Critical | Reproduced | The 5V trunk crosses signal and ground pads on the back copper | Open | CIB-16 board |
| REV6-B-03 | Confirmed design defect | Medium | Reproduced | All three test points are unconnected | Open | CIB-16 board |
| REV6-B-04 | Confirmed design defect | Medium | Reproduced | Board labels are misplaced and pin 1 is unmarked | Open | CIB-16 board |
| REV6-B-05 | Suspected defect | Medium | Partly reproduced | Header holes are too small for standard square pins | Open | CIB-16 board |
| REV6-B-06 | Confirmed design defect | Medium | Reproduced | Driver headers have no space between them | Open | CIB-16 board |
| REV6-B-07 | Confirmed design defect | Low | Reproduced | Board documents disagree with each other | Open | CIB-16 board |
| REV6-Q-01 | Confirmed design defect | High | Reproduced | All four legs carry the wrong label | Open | Quadrupeds |
| REV6-Q-02 | Confirmed design defect | High | Reproduced | Right-side HFE and KFE directions differ between the CAD and the register | Open | Quadrupeds |
| REV6-Q-03 | Confirmed design defect | Medium | Reproduced | Hip motor cases intersect | Open | Quadrupeds |
| REV6-Q-04 | Confirmed design defect | Medium | Reproduced | The hip carrier is missing and the joint chain is broken | Open | Quadrupeds |
| REV6-Q-05 | Confirmed design defect | Low | Reproduced | Flange holes break through the flange edge | Open | Quadrupeds |
| REV6-Q-06 | Confirmed design defect | Low | Reproduced | Small envelope errors | Open | Quadrupeds |
| REV6-I-01 | Confirmed missing input | High | Reproduced | There is no native schematic | Open | CIB-16 board |
| REV6-I-02 | Confirmed missing input | High | Reproduced | Board electrical limits and connectors are undefined | Open | Decisions and inputs |
| REV6-I-03 | Confirmed missing input | Medium | Reproduced | The ground pour is unfilled | Open | CIB-16 board |
| REV6-I-04 | Confirmed missing input | High | Reproduced | The body has no hip openings or mounts | Open | Quadrupeds |
| REV6-I-05 | Confirmed missing input | Medium | Reproduced | Zero pose and joint limits are undefined | Open | Decisions and inputs |
| REV6-I-06 | Confirmed missing input | High | Reproduced | Actuators, loads and materials are not selected | Open | Decisions and inputs |
| REV6-V-01 | Validation limitation | Medium | Historical | KiCad had not been run on 27 December | Closed | Issue 96 |
| REV6-V-02 | Validation limitation | Low | Reproduced | The CAD was not rebuilt | Open | Issue 96 |
| REV6-V-03 | Validation limitation | Medium | Reproduced | The Rev3 native models are not available | Open | Decisions and inputs |
| REV6-V-04 | Validation limitation | Medium | Reproduced | Only the static pose was assessed | Open | Issue 96 |
| REV6-A-01 | Confirmed design defect | High | Reproduced | Wrist axes differ between the CAD and the register | Open | Arms |
| REV6-A-02 | Confirmed design defect | High | Reproduced | Right-arm joint signs differ between the CAD and the register | Open | Arms |
| REV6-N-01 | Confirmed design defect | High | Reproduced | The DA-04 base and torso are turned 90° | Open | Arms |
| REV6-N-02 | Confirmed design defect | Medium | Reproduced | The DA-01 base is turned 90° | Open | Arms |
| REV6-N-03 | Confirmed design defect | High | Reproduced | The arms are not attached to the body | Open | Arms |
| REV6-N-04 | Confirmed design defect | High | Reproduced | The DA-04 elbow and wrist are only 20 mm apart | Open | Arms |
| REV6-N-05 | Confirmed design defect | Medium | Reproduced | DA-04 shoulder spacing is 400 mm, not the 600 mm target | Open | Arms |
| REV6-N-06 | Confirmed design defect | Low | Reproduced | DA-04 drive origins are at opposite corners | Open | Arms |
| REV6-N-07 | Confirmed design defect | Medium | Reproduced | The board doesn’t carry the required warning | Open | CIB-16 board |
| REV6-N-08 | Confirmed design defect | Low | Reproduced | Board footprints don’t match their library | Open | CIB-16 board |

## Details

### REV6-B-01: Paired signal tracks overlap on the front copper

- **Classification:** Confirmed design defect
- **Severity:** Critical
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** CIB-16. `KMECH-CIB-16.kicad_pcb` lines 387 to 482; J1 to J18; all 16 channels.
- **Description and source:** On each of the 48 channel rows, two nets share one line on F.Cu. This joins CMD_P to CMD_N, DRV_EN to DRV_FAULT and +5V_LOGIC to GND on every channel. For CH01, net 1 runs from x = 15 to 80 mm and net 2 from x = 17.54 to 82.54 mm, both at y = 14 mm. Source: Findings report, 27 Dec 2026, B-01.
- **How to reproduce:** Run `board_check.py`, or compare the start, end, layer and net of lines 387 to 392.
- **Evidence:** KiCad DRC: `shorting_items` 125 and `tracks_crossing` 48 in total for B-01 and B-02 (`logs/drc/CIB16_as_saved.rpt`). `logs/20_board_geometry.log`: 48 track-to-track contacts between different nets.
- **Required correction:** Reroute so that no two nets share a path, then run DRC.
- **Suggested owner:** Electrical design owner
- **Independent verification:** DRC with no shorts or clearance errors, plus a netlist comparison, by someone other than the person who reroutes.

### REV6-B-02: The 5V trunk crosses signal and ground pads on the back copper

- **Classification:** Confirmed design defect
- **Severity:** Critical
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** CIB-16. `KMECH-CIB-16.kicad_pcb` lines 483, 486 and 487; J1, J2 and J19; channels 2 to 8 and 10 to 16.
- **Description and source:** The B.Cu trunk runs down x = 80 and x = 115 mm, which are the pin columns of J1 and J2. It touches 28 signal pads, and it crosses the GND pin of J19. Source: Findings report, 27 Dec 2026, B-02.
- **How to reproduce:** Run `board_check.py`. With the front tracks ignored, one group of 30 nets remains: +5V_LOGIC, GND and 28 signals.
- **Evidence:** KiCad DRC: `shorting_items` 125 and `tracks_crossing` 48 in total for B-01 and B-02 (`logs/drc/CIB16_as_saved.rpt`). `logs/20_board_geometry.log`, line "if the F.Cu tracks are ignored".
- **Required correction:** Move the trunk clear of the pin columns and away from J19 pin 2. Set its width from the real 5V load.
- **Suggested owner:** Electrical design owner
- **Independent verification:** As for REV6-B-01.

### REV6-B-03: All three test points are unconnected

- **Classification:** Confirmed design defect
- **Severity:** Medium
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** CIB-16. `KMECH-CIB-16.kicad_pcb` lines 489 to 491; `KMECH-CIB-16.net`.
- **Description and source:** No track reaches TP1, TP2 or TP3, and the netlist leaves them out. TP2 is on the front copper, the ground pour is on the back, and the board has no vias. Source: Findings report, 27 Dec 2026, B-03.
- **How to reproduce:** Run `board_check.py` and read the UNCONNECTED and netlist lines.
- **Evidence:** KiCad DRC lists all three test points as unconnected, with and without zones refilled (`logs/drc/`). `logs/20_board_geometry.log`.
- **Required correction:** Add the test points to the schematic and netlist, then route them.
- **Suggested owner:** Electrical design owner
- **Independent verification:** DRC with no unconnected items, plus a netlist comparison.

### REV6-B-04: Board labels are misplaced and pin 1 is unmarked

- **Classification:** Confirmed design defect
- **Severity:** Medium
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** CIB-16. `KMECH-CIB-16.kicad_pcb`: 28 reference labels, the text on line 79, and pad 1 of all 21 headers.
- **Description and source:** Label offsets hold board positions instead of positions relative to the part, so 18 labels land off the board and 10 are displaced. The motor-power warning is centred 5 mm from the left edge, so part of it runs off the board. Pad 1 is round on the board but square in the footprint library. Source: Findings report, 27 Dec 2026, B-04.
- **How to reproduce:** Run `board_check.py` and read the reference text and footprint lines.
- **Evidence:** `logs/plots/F.SilkS.svg` shows where KiCad draws the labels. DRC reports the warning text as clipped by the board edge. `logs/20_board_geometry.log`.
- **Required correction:** Use offsets relative to each part, move the warning inboard and restore the pin 1 mark.
- **Suggested owner:** Electrical design owner
- **Independent verification:** Review of a plotted silkscreen, and a footprint comparison against the library.

### REV6-B-05: Header holes are too small for standard square pins

- **Classification:** Suspected defect
- **Severity:** Medium
- **Evidence basis:** Partly reproduced
- **Status:** Open
- **Affected:** CIB-16. `KMECH-CIB-16.kicad_pcb`: all 198 header holes; `Kritva_Interfaces.pretty`.
- **Description and source:** The 0.90 mm hole size is confirmed. The misfit is suspected, because no connector is selected. A 0.64 mm square pin measures 0.905 mm across its corners, and Samtec recommends 1.02 mm holes for its TSW header. Source: Findings report, 27 Dec 2026, B-05.
- **How to reproduce:** Read the drill sizes in `board_check.py` output, then compare them with the chosen connector’s datasheet.
- **Evidence:** `logs/20_board_geometry.log`, drills line. Samtec TSW datasheet, used as a typical example only.
- **Required correction:** Set the hole size from the chosen connector’s datasheet.
- **Suggested owner:** Electrical design owner
- **Independent verification:** Check the drill table against the approved connector datasheet.

### REV6-B-06: Driver headers have no space between them

- **Classification:** Confirmed design defect
- **Severity:** Medium
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** CIB-16. `KMECH-CIB-16.kicad_pcb`: J3 to J10 and J11 to J18.
- **Description and source:** The next header starts one 2.54 mm pitch after the last row, so eight headers read as one strip. Their printed outlines overlap by 2.38 mm. Source: Findings report, 27 Dec 2026, B-06.
- **How to reproduce:** Compare the outline of J3 (y = 12 to 22 mm) with J4 (y = 19.62 to 29.62 mm).
- **Evidence:** KiCad DRC reports 14 overlapping silkscreen outlines, one for each pair of neighbouring headers (`logs/drc/CIB16_as_saved.rpt`). Board file, lines 186 to 200.
- **Required correction:** Increase the spacing to suit a keyed connector.
- **Suggested owner:** Electrical design owner
- **Independent verification:** Courtyard check in DRC, plus a fit check against the connector drawing.

### REV6-B-07: Board documents disagree with each other

- **Classification:** Confirmed design defect
- **Severity:** Low
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** CIB-16. `ELECTRICAL_DESIGN_BASIS.md` line 55, `KMECH-CIB-16_ELECTRICAL_SPEC.md` lines 22 and 23, layout preview.
- **Description and source:** The design basis lists only J20 for the E-stop monitor, but the specification and board have J20 and J21. The preview shows TP1 to TP4 and no J21, but the board has three test points. Source: Findings report, 27 Dec 2026, B-07.
- **How to reproduce:** Compare those lines with the text in the preview SVG.
- **Evidence:** The three files named above.
- **Required correction:** Update the documents from the corrected board.
- **Suggested owner:** Electrical design owner
- **Independent verification:** Document review against the released board file.

### REV6-Q-01: All four legs carry the wrong label

- **Classification:** Confirmed design defect
- **Severity:** High
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** QR-02 and QR-04. `model.py` lines 80 and 81, joint frame register, channel map, harness register, part register, `MODEL_CONFIG.json`, STEP part names and the load schedule.
- **Description and source:** Both specifications state X forward and Y left. On that basis FL is at the rear left, FR at the front left, RL at the rear right and RR at the front right. FL_HAA is at (−140, +100, 390) mm on QR-02 and (−170, +100, 630) mm on QR-04, so both are rear hips. Source: Findings report, 27 Dec 2026, Q-01, and the assignment.
- **How to reproduce:** Run `registers_vs_step.py` and compare each label with its position.
- **Evidence:** `logs/12_registers_QR-02.log`, `logs/12_registers_QR-04.log`.
- **Required correction:** Assign FL (+, +), FR (+, −), RL (−, +) and RR (−, −), then update every listed file together.
- **Suggested owner:** Mechanical design owner, with the control owner
- **Independent verification:** Compare label and position for all 24 joints after the change, and confirm the physical front with the owner.

### REV6-Q-02: Right-side HFE and KFE directions differ between the CAD and the register

- **Classification:** Confirmed design defect
- **Severity:** High
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** QR-02 and QR-04. RL and RR joints, register rows 9, 10, 12 and 13; `model.py` lines 87 and 89.
- **Description and source:** The register gives (0, −1, 0). The output shaft in the STEP points to +Y on both sides. The mismatch is confirmed, but which one is right depends on a sign convention that nobody has recorded. As registered, a positive HFE command moves left feet backward and right feet forward. Source: Findings report, 27 Dec 2026, Q-02.
- **How to reproduce:** Run `registers_vs_step.py` and look for OPPOSITE SIGN.
- **Evidence:** `logs/12_registers_QR-02.log`, `logs/12_registers_QR-04.log`.
- **Required correction:** Record one sign convention, then align the CAD and register to it.
- **Suggested owner:** Mechanical design owner, with the control owner
- **Independent verification:** Compare every register axis with the CAD axis, then check signs against the agreed convention.

### REV6-Q-03: Hip motor cases intersect

- **Classification:** Confirmed design defect
- **Severity:** Medium
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** QR-02 and QR-04. HAA and HFE motor cases in all eight hips; `model.py` lines 82 to 87; interface IF-02.
- **Description and source:** The cases overlap by 5.5 mm in height on QR-02 and 6.3 mm on QR-04. The shared volume is 1,501 mm³ and 1,886 mm³ per hip. Source: Findings report, 27 Dec 2026, Q-03.
- **How to reproduce:** Run `step_check.py` and read the overlap list for MOTOR_GEARCASE pairs.
- **Evidence:** `logs/10_step_check_QR-02.log`, `logs/10_step_check_QR-04.log`, `logs/15_mech_numbers.log`.
- **Required correction:** Set the hip offset from the selected actuators.
- **Suggested owner:** Mechanical design owner
- **Independent verification:** Interference check with real actuator envelopes.

### REV6-Q-04: The hip carrier is missing and the joint chain is broken

- **Classification:** Confirmed design defect
- **Severity:** Medium
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** QR-02 and QR-04. Joint frame register, part register, specification section 3.
- **Description and source:** HAA rows end at names such as `FL_HIP_CARRIER`, but every HFE row starts at `HIP_CARRIER`, which no row defines. The specification lists hip carriers, but no part has that name. Source: Findings report, 27 Dec 2026, Q-04.
- **How to reproduce:** Run `registers_vs_step.py` and read the undefined parents line, then search the part register for CARRIER.
- **Evidence:** `logs/12_registers_QR-02.log`, `logs/12_registers_QR-04.log`.
- **Required correction:** Use the leg-specific names, and add a carrier part when CAD changes are authorized.
- **Suggested owner:** Mechanical design owner
- **Independent verification:** Build the joint tree from the register and confirm that it is one connected chain.

### REV6-Q-05: Flange holes break through the flange edge

- **Classification:** Confirmed design defect
- **Severity:** Low
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** All four assemblies. 152 holes on 38 output flanges; `model.py` line 62.
- **Description and source:** The outer edge of each hole is at 1.049 times the flange radius, so the holes are open notches. The files mark the pattern as visual only. The earlier report counted the quadrupeds; this check shows the same on DA-01 and DA-04. Source: Findings report, 27 Dec 2026, Q-05.
- **How to reproduce:** Run `mech_numbers.py`, or calculate (0.57 × √2 + 0.075) ÷ 0.84.
- **Evidence:** `logs/15_mech_numbers.log`.
- **Required correction:** Replace the pattern with the real actuator interface, or move the holes inward.
- **Suggested owner:** Mechanical design owner
- **Independent verification:** Measure the edge distance in the revised STEP.

### REV6-Q-06: Small envelope errors

- **Classification:** Confirmed design defect
- **Severity:** Low
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** QR-02 and QR-04. Body, tray, foot pads, sensor pod; QR-02 specification.
- **Description and source:** QR-02 feet stop 1 mm above the ground plane. The tray sticks out below the body by 3.5 mm on QR-02 and 3 mm on QR-04. The QR-04 sensor pod floats 4.5 mm above the body. The QR-02 specification lists a sensor pod that the model doesn’t contain. Source: Findings report, 27 Dec 2026, Q-06.
- **How to reproduce:** Run `mech_numbers.py`.
- **Evidence:** `logs/15_mech_numbers.log`, `logs/13_connectivity_QR-04.log`.
- **Required correction:** Correct these in the next authorized CAD revision.
- **Suggested owner:** Mechanical design owner
- **Independent verification:** Measure the same faces in the revised STEP.

### REV6-I-01: There is no native schematic

- **Classification:** Confirmed missing input
- **Severity:** High
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** CIB-16 project folder.
- **Description and source:** The folder has no `.kicad_sch` file. The netlist and the schematic image can’t replace it. Source: Findings report, 27 Dec 2026, I-01.
- **How to reproduce:** Search the package for `.kicad_sch`.
- **Evidence:** `logs/00_inventory.txt`.
- **Required correction:** Capture the schematic in KiCad.
- **Suggested owner:** Electrical design owner
- **Independent verification:** ERC on the native schematic, then a schematic-to-board comparison.

### REV6-I-02: Board electrical limits and connectors are undefined

- **Classification:** Confirmed missing input
- **Severity:** High
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** CIB-16. Specification sections 3 and 5, BOM, power tree, load schedule.
- **Description and source:** Protocol, logic levels, 5V current, protection and every connector part number are TBD. All 44 load rows are blank in all six required fields. Source: Findings report, 27 Dec 2026, I-02.
- **How to reproduce:** Run the power-budget tool on the load schedule. It exits with code 2.
- **Evidence:** `logs/21_power_budget.log`.
- **Required correction:** Supply controller, driver and connector datasheets and fill in the load schedule.
- **Suggested owner:** Electrical design owner, with the controller and driver owners
- **Independent verification:** Rerun the power-budget tool with sourced values and review the trace widths.

### REV6-I-03: The ground pour is unfilled

- **Classification:** Confirmed missing input
- **Severity:** Medium
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** CIB-16. `KMECH-CIB-16.kicad_pcb` line 492.
- **Description and source:** The B.Cu GND zone is defined but has no stored fill, so J20, J21 and TP2 have no ground connection in the saved file. Source: Findings report, 27 Dec 2026, I-03.
- **How to reproduce:** Run `board_check.py` and read the zones line.
- **Evidence:** KiCad DRC lists 19 unconnected GND items as saved. A refill on a scratch copy leaves 2: TP2, and the split between J19 and the J20 and J21 ground, because the 5V trunk crosses J19’s ground pin. `logs/20_board_geometry.log`.
- **Required correction:** Refill after rerouting. TP2 also needs a via.
- **Suggested owner:** Electrical design owner
- **Independent verification:** DRC with zones refilled and no unconnected GND items.

### REV6-I-04: The body has no hip openings or mounts

- **Classification:** Confirmed missing input
- **Severity:** High
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** QR-02 and QR-04. Body solid and interface IF-01.
- **Description and source:** The body is a solid block. About 124 of 165 mm of each QR-02 thigh lies inside it, and 167 of 313 mm on QR-04. Source: Findings report, 27 Dec 2026, I-04.
- **How to reproduce:** Run `mech_numbers.py`.
- **Evidence:** `logs/15_mech_numbers.log`, `logs/10_step_check_QR-02.log`, `logs/10_step_check_QR-04.log`.
- **Required correction:** Define hip datums, openings and mounts.
- **Suggested owner:** Mechanical design owner
- **Independent verification:** Interference and mounting review on the revised body.

### REV6-I-05: Zero pose and joint limits are undefined

- **Classification:** Confirmed missing input
- **Severity:** Medium
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** All four assemblies. Joint frame registers.
- **Description and source:** All 40 rows give `TBD_OWNER` for both limits, and the zero pose is provisional. On the quadrupeds the links lean 12° to 20° out of the plane in which the HFE and KFE axes turn. The earlier report covered the quadrupeds only. Source: Findings report, 27 Dec 2026, I-05.
- **How to reproduce:** Read the range columns, then run `mech_numbers.py`.
- **Evidence:** Joint frame registers, `logs/15_mech_numbers.log`.
- **Required correction:** Define the zero pose, limits and leg plane.
- **Suggested owner:** Mechanical design owner, with the control owner
- **Independent verification:** Review the completed joint records, then run a range-of-motion check.

### REV6-I-06: Actuators, loads and materials are not selected

- **Classification:** Confirmed missing input
- **Severity:** High
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** All four assemblies. Part and interface registers.
- **Description and source:** No actuator, gearbox, material or load case is recorded, so strength, torque, thermal and power checks can’t be done. Source: Findings report, 27 Dec 2026, I-06.
- **How to reproduce:** Read the interface registers. Datum, fastener, load, clearance and service entries are all TBD.
- **Evidence:** Interface registers in the four concept folders.
- **Required correction:** Select actuators and approve load cases.
- **Suggested owner:** Mechanical design owner, with the actuator owner
- **Independent verification:** Independent review of calculations made from the approved inputs.

### REV6-V-01: KiCad had not been run on 27 December

- **Classification:** Validation limitation
- **Severity:** Medium
- **Evidence basis:** Historical
- **Status:** Closed
- **Affected:** CIB-16.
- **Historical observation, 27 December 2026:** KiCad had not been run. This was right at that date.
- **Later result, 28 December 2026:** KiCad 10.0.9 DRC was run on a scratch copy. The board failed, and KiCad reported the same shorts as the scripts.
- **Status note:** Closed, because the later run superseded the observation. KiCad was built from source, because its packages couldn’t be reached here. ERC is still blocked by REV6-I-01. Source: Findings report, 27 Dec 2026, V-01.
- **How to reproduce:** Read the tool versions and the DRC log.
- **Evidence:** `logs/09_kicad_version.log`, `logs/31_drc_as_saved.log`, `logs/34_drc_compare_as_saved.log`.
- **Required correction:** None. Repeating the check with an official KiCad package is advisable, and issue 96 tracks it.
- **Suggested owner:** Validator
- **Independent verification:** A second person reruns the logged DRC command.

### REV6-V-02: The CAD was not rebuilt

- **Classification:** Validation limitation
- **Severity:** Low
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** All four assemblies.
- **Description and source:** Partly closed. The STEP files were opened and checked in CadQuery 2.8.0 and FreeCAD 26.3. The rebuild is still blocked by D-003. Source: Findings report, 27 Dec 2026, V-02.
- **How to reproduce:** Read checks M-01 to M-06 in the mechanical report.
- **Evidence:** `logs/10_step_check_*.log`, `logs/14_freecad_step.log`.
- **Required correction:** Record a decision on the rebuild, then run it on a scratch copy.
- **Suggested owner:** Programme owner
- **Independent verification:** Compare the rebuilt geometry with the submitted STEP.
- **Update, 29 December 2026:** program decision D-244 is in effect and allows the rebuild. The rebuild has not been run.

### REV6-V-03: The Rev3 native models are not available

- **Classification:** Validation limitation
- **Severity:** Medium
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** All four assemblies.
- **Description and source:** The repository has no Rev3 native CAD. The specifications say that they had rendered views only. The robot front therefore comes from D-192 and the specifications, not from the original model. Source: Findings report, 27 Dec 2026, V-03.
- **How to reproduce:** Search the repository for native CAD files.
- **Evidence:** Section 1 of each `REV6_DESIGN_SPEC.md`.
- **Required correction:** Supply the native Rev3 files, or confirm the frame of each robot.
- **Suggested owner:** Concept author
- **Independent verification:** Compare frame and envelope with the native files.

### REV6-V-04: Only the static pose was assessed

- **Classification:** Validation limitation
- **Severity:** Medium
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** All four assemblies.
- **Description and source:** Collisions in motion, cable movement, strength and heat remain unknown. Source: Findings report, 27 Dec 2026, V-04.
- **How to reproduce:** Read checks M-18 to M-23 in the mechanical report.
- **Evidence:** Mechanical report, section 2.
- **Required correction:** Supply the inputs named in REV6-I-04 to REV6-I-06.
- **Suggested owner:** Mechanical design owner
- **Independent verification:** Range-of-motion study with approved limits.

### REV6-A-01: Wrist axes differ between the CAD and the register

- **Classification:** Confirmed design defect
- **Severity:** High
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** DA-01 and DA-04, all four wrists. `model.py` line 92 (DA-01) and line 107 (DA-04); registers.
- **Description and source:** The CAD wrist turns about Y, which runs along the arm, so it rolls. The register says X, which is pitch, and the specifications also call it wrist pitch. The output shafts also point to +Y on both arms, so on the right arm the shaft points back into the forearm instead of toward the tool. Source: Findings report, 27 Dec 2026, other observations, and the assignment.
- **How to reproduce:** Run `registers_vs_step.py` and look for DIFFERENT AXIS.
- **Evidence:** `logs/12_registers_DA-01.log`, `logs/12_registers_DA-04.log`, `logs/15_mech_numbers.log`.
- **Required correction:** Confirm the intended wrist motion, then align the CAD and register. Mirror the right wrist.
- **Suggested owner:** Mechanical design owner, with the control owner
- **Independent verification:** Compare all wrist axes in the revised STEP and register.

### REV6-A-02: Right-arm joint signs differ between the CAD and the register

- **Classification:** Confirmed design defect
- **Severity:** High
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** DA-01 right elbow; DA-04 right shoulder pitch and right elbow.
- **Description and source:** The register gives −X, but the output shaft in the STEP points to +X. The mismatch is confirmed, but which one is right depends on a sign convention that nobody has recorded. The registers mirror the pitch joints between left and right but give both shoulder yaw joints +Z, so one positive command swings the two arms in opposite directions. Source: Findings report, 27 Dec 2026, other observations, and the assignment.
- **How to reproduce:** Run `registers_vs_step.py` and look for OPPOSITE SIGN.
- **Evidence:** `logs/12_registers_DA-01.log`, `logs/12_registers_DA-04.log`.
- **Required correction:** Record one sign convention for both arms, then align the CAD and register to it.
- **Suggested owner:** Mechanical design owner, with the control owner
- **Independent verification:** Check each sign against the agreed convention.

### REV6-N-01: The DA-04 base and torso are turned 90°

- **Classification:** Confirmed design defect
- **Severity:** High
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** DA-04. `model.py` lines 79 and 89; interfaces IF-01 to IF-03.
- **Description and source:** The DA-04 README gives the base as 500 mm wide by 600 mm long, with width on the left-right axis, and a 400 mm torso width. With X forward and Y left, the CAD makes the base 600 mm wide and 500 mm long, and the torso 250 mm wide. This changes the wheel spacing, stability and shoulder mounting. New in this validation.
- **How to reproduce:** Run `mech_numbers.py`, then compare with the DA-04 README, lines 64, 65 and 153.
- **Evidence:** `logs/15_mech_numbers.log`.
- **Required correction:** Confirm the frame, then swap the X and Y sizes of the affected parts.
- **Suggested owner:** Mechanical design owner
- **Independent verification:** Measure the base and torso in the revised STEP against the README.

### REV6-N-02: The DA-01 base is turned 90°

- **Classification:** Confirmed design defect
- **Severity:** Medium
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** DA-01. `model.py` line 78.
- **Description and source:** The DA-01 README gives the base as 300 mm wide by 250 mm deep. The CAD makes it 250 mm wide and 300 mm deep. The enclosure (240 × 190 mm) may be turned as well, but its target size isn’t recorded. New in this validation.
- **How to reproduce:** Run `mech_numbers.py`, then compare with the DA-01 README, line 58.
- **Evidence:** `logs/15_mech_numbers.log`.
- **Required correction:** Confirm the frame, then swap the X and Y sizes.
- **Suggested owner:** Mechanical design owner
- **Independent verification:** Measure the base in the revised STEP against the README.

### REV6-N-03: The arms are not attached to the body

- **Classification:** Confirmed design defect
- **Severity:** High
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** DA-01 and DA-04. Interface IF-03 in both, and IF-02 in DA-04.
- **Description and source:** No part joins the arms to the body. The gap is 42.7 mm on DA-01 and 47.3 mm on DA-04. The DA-04 torso also floats 54 mm above the chassis deck, and the optional DA-01 mast floats 65 mm above the cover. The CAD therefore shows no load path at these interfaces. On DA-04 the turned torso (N-01) probably causes the arm gap. New in this validation.
- **How to reproduce:** Run `connectivity.py`, which groups parts that touch.
- **Evidence:** `logs/13_connectivity_DA-01.log`, `logs/13_connectivity_DA-04.log`.
- **Required correction:** Add shoulder mounts and a torso support when CAD changes are authorized.
- **Suggested owner:** Mechanical design owner
- **Independent verification:** Rerun the contact check and confirm one connected assembly.

### REV6-N-04: The DA-04 elbow and wrist are only 20 mm apart

- **Classification:** Confirmed design defect
- **Severity:** High
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** DA-04, both arms. `model.py` lines 105 to 107; interface IF-05; register rows for CH03, CH04, CH07 and CH08.
- **Description and source:** The joint spacings are 200, 200 and 20 mm. Interface IF-05 assumes 200 mm from the second arm segment to the wrist. The elbow and wrist motor cases share 5,050 mm³. The CAD part named forearm sits between the shoulder and the elbow, which the register calls the upper arm. New in this validation.
- **How to reproduce:** Run `mech_numbers.py` and `step_check.py`.
- **Evidence:** `logs/15_mech_numbers.log`, `logs/10_step_check_DA-04.log`.
- **Required correction:** Agree the arm link lengths and joint order, then correct the CAD, register and part names together.
- **Suggested owner:** Mechanical design owner
- **Independent verification:** Compare joint spacing and link names across the CAD, register and interface list.

### REV6-N-05: DA-04 shoulder spacing is 400 mm, not the 600 mm target

- **Classification:** Confirmed design defect
- **Severity:** Medium
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** DA-04. Joint frame register, `MODEL_CONFIG.json`.
- **Description and source:** The README target is 600 mm from shoulder to shoulder. The CAD uses 400 mm, and the model file records it as an assumption. The arms also span 1,320 mm against a target of 1,200 mm, which the author has disclosed. New in this validation.
- **How to reproduce:** Compare the shoulder origins with the DA-04 README, line 62.
- **Evidence:** `logs/12_registers_DA-04.log`.
- **Required correction:** Decide the shoulder spacing, reach and overall width together, because the printed targets conflict.
- **Suggested owner:** Programme owner and mechanical design owner
- **Independent verification:** Measure shoulder spacing and span in the revised STEP.

### REV6-N-06: DA-04 drive origins are at opposite corners

- **Classification:** Confirmed design defect
- **Severity:** Low
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** DA-04. Register rows for CH09 and CH10.
- **Description and source:** Each row stands for a pair of wheels, but the left origin is at the rear wheel (−215, +270) and the right origin is at the front wheel (+215, −270). New in this validation.
- **How to reproduce:** Compare the two origins with the wheel positions in `mech_numbers.py` output.
- **Evidence:** `logs/12_registers_DA-04.log`, `logs/15_mech_numbers.log`.
- **Required correction:** Use one datum for both sides, such as the middle of each wheel pair.
- **Suggested owner:** Mechanical design owner
- **Independent verification:** Check both origins against the wheel centres.

### REV6-N-07: The board doesn’t carry the required warning

- **Classification:** Confirmed design defect
- **Severity:** Medium
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** CIB-16. `KMECH-CIB-16.kicad_pcb` lines 74 to 79.
- **Description and source:** The assignment requires the label NOT FOR FABRICATION, POWER-UP OR CONNECTION. The board text doesn’t include it. The specification has a similar status line, but someone who opens only the board file won’t see it. New in this validation.
- **How to reproduce:** Search the board file for FABRICATION.
- **Evidence:** `logs/20_board_geometry.log`, gr_text line.
- **Required correction:** Add the label to the board and its plots in the corrective work.
- **Suggested owner:** Electrical design owner
- **Independent verification:** Check the silkscreen plot.
- **Update, 29 December 2026:** a warning was added to the board README and electrical specification. This finding stays Open. It can be marked Fixed only when the warning is on the board and in its plots.

### REV6-N-08: Board footprints don’t match their library

- **Classification:** Confirmed design defect
- **Severity:** Low
- **Evidence basis:** Reproduced
- **Status:** Open
- **Affected:** CIB-16. `KMECH-CIB-16.kicad_pcb`: all 21 headers and 4 mounting holes; `Kritva_Interfaces.pretty`; `fp-lib-table`.
- **Description and source:** KiCad reports that 25 footprints differ from the local library copy. The headers differ in pad 1 shape and printed outline. The three test points use a TestPoint library that the project doesn’t set up. Updating footprints from the library would therefore change the board without warning. New in this validation.
- **How to reproduce:** Run the logged DRC command and read the lib_footprint entries.
- **Evidence:** `logs/drc/CIB16_as_saved.rpt`, `logs/20_board_geometry.log`.
- **Required correction:** Choose one version of each footprint and make the board and library match.
- **Suggested owner:** Electrical design owner
- **Independent verification:** DRC with no library mismatch warnings.
