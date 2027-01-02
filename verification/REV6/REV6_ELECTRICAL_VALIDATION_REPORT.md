# Rev6 electrical validation report: KMECH-CIB-16

Assessed commit: `bbdd5d5a00cecaea3620e51b7b7da0957f25029d` (PR 95, still its head on 28 Dec 2026)
Date: 28 December 2026
Prepared by: Claude, as validator only
Status: for engineering review. This is not programme approval, engineering sign-off or authorization for physical work.

> **Edited 29 December 2026.** Finding labels now separate confirmed design defects, suspected defects, confirmed missing inputs and validation limitations. Results and measurements are unchanged. Nothing in the check results has changed. File paths omit the `repo/` prefix that they had at the assessed commit.

**NOT FOR FABRICATION, POWER-UP OR CONNECTION.**

## 1. Result

The board fails. KiCad 10.0.9 DRC confirms that 5V is shorted to ground and that 66 of the 67 nets are shorted to at least one other net. ERC is BLOCKED because there is no native schematic, and the power budget is BLOCKED because every load value is blank.

| PASS | FAIL | BLOCKED | NOT RUN |
|---:|---:|---:|---:|
| 9 | 12 | 7 | 2 |

Claude also wrote the 27 December findings report, so this validation is not independent of that author. The checks here use new scripts and, where they could be run, the pinned tools. A named, qualified person still needs to verify the findings. After a correction, a Critical or High finding can be marked Fixed. It can’t be marked Verified until that person records an independent check.

## 2. Checks

| ID | Check | Result | Evidence and reason | Log |
|---|---|---|---|---|
| E-01 | Inventory of native KiCad inputs | PASS | Board, project, footprint library and netlist are present. The schematic is missing. | `logs/00_inventory.txt` |
| E-02 | ERC | BLOCKED | No native schematic (I-01). The netlist and image were not used as substitutes. | — |
| E-03 | DRC in KiCad 10.0.9 | FAIL | 423 errors and 99 warnings, plus 21 unconnected items as saved. | `logs/drc/CIB16_as_saved.rpt` |
| E-04 | Shorts between nets | FAIL | 66 of 67 nets are shorted to another net (B-01, B-02). | `logs/34_drc_compare_as_saved.log` |
| E-05 | Unconnected pads and nets | FAIL | 21 items as saved and 4 after a zone refill: all three test points and a split in GND (B-03, I-03). | `logs/35_drc_compare_refilled.log` |
| E-06 | Connector pins agree across pinout, netlist and board | PASS | All 96 pinout rows match, and all 198 netlist pins match the board. | `logs/20_board_geometry.log` |
| E-07 | Netlist covers every board net pad | FAIL | TP1, TP2 and TP3 are missing from the netlist (B-03). | `logs/20_board_geometry.log` |
| E-08 | Schematic-to-board comparison | BLOCKED | No native schematic (I-01). | — |
| E-09 | Footprints match the library | FAIL | 25 of 28 differ, and the library for the other 3 isn’t set up (N-08). | `logs/drc/CIB16_as_saved.rpt` |
| E-10 | Pin 1 marks and reference labels | FAIL | Pin 1 is unmarked, and all 28 labels are off the board or displaced (B-04). | `logs/plots/F.SilkS.svg` |
| E-11 | Header hole size against the connector | BLOCKED | No connector is selected. The 0.90 mm holes look too small for standard pins (B-05). | `logs/20_board_geometry.log` |
| E-12 | Header spacing | FAIL | Neighbouring header outlines overlap by 2.38 mm (B-06). | `logs/drc/CIB16_as_saved.rpt` |
| E-13 | Board outline | PASS | Closed 200 × 160 mm rectangle, as specified. | `logs/20_board_geometry.log` |
| E-14 | Mounting holes | PASS | Four 3.2 mm unplated holes, 5 mm from each edge. | `logs/20_board_geometry.log` |
| E-15 | Copper clearance between nets | FAIL | Clearance is zero wherever nets touch. No other gap is under the 0.20 mm rule. | `logs/20_board_geometry.log` |
| E-16 | Copper to board edge | PASS | The nearest track or pad is 13.15 mm from the edge. The zone outline is 2 mm inside. | `logs/20_board_geometry.log` |
| E-17 | Ground zone | FAIL | The zone has no stored fill, and a refill still leaves GND split (I-03). | `logs/35_drc_compare_refilled.log` |
| E-18 | Power and ground connectivity | FAIL | +5V_LOGIC is shorted to GND (B-01, B-02). | `logs/34_drc_compare_as_saved.log` |
| E-19 | 5V input pin assignment | PASS | J19 pin 1 is +5V_LOGIC and pin 2 is GND in the board and netlist. This covers the assignment only. | `logs/20_board_geometry.log` |
| E-20 | Protection components | BLOCKED | None are fitted, and there are no electrical limits to judge that against (I-02). | — |
| E-21 | BOM quantities against the board | PASS | 2, 16, 3, 4 and 3 items in the BOM match the 28 footprints. | `logs/20_board_geometry.log` |
| E-22 | Component ratings and part numbers | BLOCKED | Every BOM part number is TBD (I-02). | — |
| E-23 | Power budget | BLOCKED | All 44 load rows are blank (I-02). | `logs/21_power_budget.log` |
| E-24 | Power-budget tool rejects missing data | PASS | It exits with code 2 and gives no total. | `logs/21_power_budget.log` |
| E-25 | Trace and connector current capacity | BLOCKED | No load, copper weight or connector rating (I-02). | — |
| E-26 | Channel names agree across the four concepts | PASS | Joint registers, channel maps and load schedule use the same names. On the quadrupeds the names themselves are wrong (Q-01). | `logs/22_system_maps.log` |
| E-27 | Board documents agree | FAIL | E-stop connector and test point lists differ (B-07). | — |
| E-28 | Not-for-fabrication label on the board | FAIL | The required wording isn’t in the board file (N-07). | `logs/20_board_geometry.log` |
| E-29 | Gerber, drill and CAM output | NOT RUN | Not requested, and the board fails DRC. | — |
| E-30 | Signal integrity, EMC, ESD, isolation and thermal checks | NOT RUN | No protocol, limits or environment are defined. No claim is made. | — |

## 3. Reported geometry-script findings

Both reported findings are reproduced, and KiCad DRC now confirms the shorts behind them.

| Reported script finding | Independent script | KiCad DRC |
|---|---|---|
| One 58-net group including GND and +5V_LOGIC | Reproduced: 58 nets | Confirmed: joining the shorted pairs that KiCad reports gives the same 58 nets |
| Four additional signal pairs | Reproduced | Confirmed: CMD_P with CMD_N, and DRV_EN with DRV_FAULT, on CH01 and CH09 |

KiCad reports shorts as pairs, not as groups. The 58-net group is therefore a calculation from KiCad’s errors, not a line in its report. KiCad and the new script agree on all 173 contacts and all 61 net pairs.

**Why the earlier report said 66 of 67 nets:** it is the same result, counted differently. The 58-net group and the four pairs contain 58 + 8 = 66 nets. Only ESTOP_MON is clean.

**Why there are two causes:** overlapping front tracks (B-01) short every channel in pairs. The 5V trunk on the back (B-02) then joins 14 channels, 5V and ground into one group. CH01 and CH09 are left as separate pairs because the trunk doesn’t reach their signal pins.

## 4. KiCad DRC

DRC ran on a scratch copy with the same SHA-256 as the submitted board. The rules came from the submitted project file.

| Violation | Severity | Count | Finding |
|---|---|---:|---|
| `shorting_items` | Error | 125 | B-01, B-02 |
| `tracks_crossing` | Error | 48 | B-01 |
| `hole_clearance` | Error | 125 | B-01, B-02 |
| `solder_mask_bridge` | Error | 125 | B-01, B-02 |
| `silk_over_copper` | Warning | 56 | B-06 |
| `silk_overlap` | Warning | 14 | B-06 |
| `lib_footprint_mismatch` | Warning | 25 | B-04, N-08 |
| `lib_footprint_issues` | Warning | 3 | N-08 |
| `silk_edge_clearance` | Warning | 1 | B-04 |
| **Total** | | **522** | |

Unconnected items are counted separately: 21 as saved, and 4 after a zone refill on a second scratch copy. The violation count is the same in both runs.

The command used `--severity-all --all-track-errors` and returned exit code 5, which means that violations exist. As a control, the same build found no shorts or unconnected items on KiCad’s own `ecc83` demo board.

By default KiCad ignores five checks: missing courtyards, track centring on vias, tuning-profile geometry, footprint filters and footprint type. None was turned off for this run. The footprints have no courtyards, so DRC can’t test part-to-part spacing. The header spacing result rests on the printed outlines.

## 5. Native KiCad inputs

| Input | Present |
|---|---|
| Board, `KMECH-CIB-16.kicad_pcb` | Yes |
| Project, `KMECH-CIB-16.kicad_pro` | Yes |
| Local footprint library, four footprints, and `fp-lib-table` | Yes |
| Netlist, `KMECH-CIB-16.net` | Yes, but it isn’t a schematic |
| Schematic, `.kicad_sch` | **No** |
| Custom design rules, `.kicad_dru` | No |

## 6. Power, polarity and protection

- **Power budget:** no figure can be given. All 44 load rows lack voltage, continuous and peak current, simultaneous factor, wire length and conductor area. The tool stops with exit code 2, as it should.
- **Polarity:** J19 pin 1 is +5V_LOGIC and pin 2 is GND in the board and netlist. The 5V trunk touches both pins, and pin 1 has no mark on the board.
- **Protection:** the BOM has no fuse, reverse-polarity, overvoltage or ESD part. The specification says that this is deliberate until the electrical limits are known.
- **Current path:** the 5V trunk is 0.60 mm wide and each header connection is 0.25 mm. Neither can be judged without the load.

Missing ratings: battery and BMS limits; 5V and 12V source tolerance, current limit and inrush; controller and driver logic levels, protocol and thresholds; connector part numbers, current and voltage ratings; copper weight and temperature rise; wire sizes and lengths.

## 7. Findings

- **REV6-B-01** (Critical, confirmed design defect): Paired signal tracks overlap on the front copper.
- **REV6-B-02** (Critical, confirmed design defect): The 5V trunk crosses signal and ground pads on the back copper.
- **REV6-I-01** (High, confirmed missing input): There is no native schematic.
- **REV6-I-02** (High, confirmed missing input): Board electrical limits and connectors are undefined.
- **REV6-B-03** (Medium, confirmed design defect): All three test points are unconnected.
- **REV6-B-04** (Medium, confirmed design defect): Board labels are misplaced and pin 1 is unmarked.
- **REV6-B-05** (Medium, suspected defect): Header holes are too small for standard square pins.
- **REV6-B-06** (Medium, confirmed design defect): Driver headers have no space between them.
- **REV6-I-03** (Medium, confirmed missing input): The ground pour is unfilled.
- **REV6-V-01** (Medium, validation limitation, closed): KiCad had not been run on 27 December. It was run on 28 December, and the board failed.
- **REV6-N-07** (Medium, confirmed design defect): The board doesn’t carry the required warning.
- **REV6-B-07** (Low, confirmed design defect): Board documents disagree with each other.
- **REV6-N-08** (Low, confirmed design defect): Board footprints don’t match their library.

Full details are in `DEFECT_REGISTER.md`.

## 8. Limits

- KiCad was built from the official 10.0.9 source, because the packages couldn’t be reached from this environment. The control board gives some assurance, but an official package should confirm the result.
- DRC checks geometry and rules. It doesn’t show that the circuit is right for its controller or drivers.
- The zone refill was made on a scratch copy only. The submitted board was not changed.
- Nothing was fabricated, powered or connected.

## 9. Inputs needed

1. The native KiCad schematic.
2. Controller, driver and connector datasheets, including pin numbering and keying.
3. A completed load schedule with a source for each value.
4. The 5V supply limits and a protection concept.
