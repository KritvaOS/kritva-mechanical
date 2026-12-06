# QR-04 â Agile Long-Leg Quadruped

| Property | Value |
|---|---|
| Document ID | KMECH-CONCEPT-QR-04 |
| Repository | `KritvaOS/kritva-mechanical` |
| Document Type | Concept Overview |
| Status | PROPOSED |
| Owner | Dinesh |
| Assigned Intern | INTERN-01 |
| Version | 0.3.0 |
| Last Updated | 2026-12-05 |
| Authority | Feasibility study; subject to owner review |
| Related Documents | `feasibility/STUDY_PLAN.md`, `feasibility/REQUIREMENTS_REGISTER.md`, `docs/images/ARTWORK_MANIFEST.json`, `REQUIREMENTS.md`, `ARCHITECTURE.md` |


## 1. Purpose and Scope

QR-04 is the long-leg, higher-ground-clearance quadruped aimed at longer stride, agile and dynamic locomotion and gait experimentation: four legs with three DOF each. This README records both sets of printed values and decides neither. It does not approve any value.

- Concept ID: QR-04
- Concept name: Agile Long-Leg Quadruped
- Family: Legged
- Complexity: High (relative engineering category, not a validated assessment)
- Assigned intern: INTERN-01
- Assessment revision: Week 4 paper assessment drafted (PROPOSED; owner review pending)

## 2. Reference Artwork

![KMECH-CONCEPT-QR-04 â Agile Long-Leg Quadruped concept design](../../../docs/images/KMECH-CONCEPT-QR-04.png)

*Concept sheet: `docs/images/KMECH-CONCEPT-QR-04.png`. This is the primary configuration reference.*

![KMECH-CROSS-SECTION-QR-04 â Agile Long-Leg Quadruped internal structure](../../../docs/images/KMECH-CROSS-SECTION-QR-04.png)

*Cross-section sheet: `docs/images/KMECH-CROSS-SECTION-QR-04.png`. This is an illustrative internal arrangement.*

Both sheets are concept artwork (evidence type C, PROPOSED, maturity L0 as proposed in the planning discussion). They are not to scale, are not CAD, and are not engineering evidence. The earlier `.svg` sketch is superseded by these sheets.

## 3. Configuration

| Item | Value | Source |
|---|---|---|
| Robot type | Agile long-leg quadruped, four legs, lightweight rigid body | Concept and Cross-section |
| Legs | 4 (front-left, front-right, rear-left, rear-right), long-leg geometry | Concept and Cross-section |
| DOF per leg | 3 (hip abduction/adduction, hip or thigh flexion/extension, knee flexion/extension) | Concept and Cross-section |
| Total leg DOF / actuators | 12 | Concept and Cross-section |
| Feet | Configurable rubber pad, spike or custom (concept); interchangeable rubber or TPU with force sensor (cross-section) | Concept and Cross-section |
| Sensors and compute | Optional top sensor module (RGB-D camera and IMU), height adjustable; Kritva Edge compute | Concept and Cross-section |
| Environment | Indoor and outdoor flat and uneven terrain testing | Concept |

## 4. CONCEPT_TARGET

Every value is printed on the artwork and is `CONCEPT_TARGET`: indicative, unapproved, and not a requirement. Requirements-register values stay `UNKNOWN` or `TBD` until the owner resolves them. Where the sheets disagree, both values are shown and marked `DISCREPANCY â OWNER REVIEW`; nothing is chosen by inference.

| Item | Value as printed | Source sheet | Status |
|---|---|---|---|
| Total actuators | 12 | Concept | CONCEPT_TARGET |
| Body length (L) | 450 mm | Concept and Cross-section | CONCEPT_TARGET |
| Body width (W) | 280 mm | Concept and Cross-section | CONCEPT_TARGET |
| Body height (H) | 320 mm | Concept and Cross-section | CONCEPT_TARGET |
| Overall length (with leg extension) | 620 mm | Concept | CONCEPT_TARGET |
| Overall width (with leg extension) | 520 mm | Concept and Cross-section | CONCEPT_TARGET |
| Target weight | 5 â 7 kg (est.) | Concept | CONCEPT_TARGET |
| Target payload | 0.5 â 1.0 kg (est.) | Concept | CONCEPT_TARGET |
| Supply voltage | 24 V DC (concept-level power indication, not a confirmed electrical interface) | Concept and Cross-section | CONCEPT_TARGET |
| Power rails shown inside | 24 V in; 5 V and 12 V rails | Cross-section | CONCEPT_TARGET |
| Primary use | Agile locomotion, longer stride, terrain adaptation, gait experimentation, research, Kritva platform demonstration | Concept | CONCEPT_TARGET |
All dimensions, DOF and actuator counts printed on both sheets agree after the cross-section sheets were regenerated on 2026-10-31. A value printed on one sheet only names that sheet. The concept sheet's own view notes say dimensions are indicative. Items not printed on either sheet (for example joint torque, speed, stride, battery capacity, camera models) stay TBD.

## 5. Mechanical Architecture

Subsystem-level description from the sheets. Materials and mechanisms are options shown on the artwork, not selections. There is no CAD.

| Element | What the artwork shows | Status |
|---|---|---|
| Body | Rigid central chassis in aluminium or carbon with modular mounting for controllers and sensors | Illustrative |
| Legs | Four symmetric three-joint long legs (hip abduction/adduction, hip flexion/extension, knee), each ending in a rubber / PU footpad | Illustrative |
| Joint assemblies | Joint housing (aluminium or CNC) with a BLDC/PMSM motor, a harmonic or planetary gearbox, an output shaft with an absolute or incremental encoder | Illustrative |
| Feet | Rubber / PU footpad | Illustrative |
| Sensor module and body mounting interface | Optional top sensor module on a height-adjustable mount; Body mounting interface: 4 Ã M5 holes and 2 Ã Ã5 mm dowels labelled 'indicative concept' on the cross-section only | Optional; see D7 |

## 6. Joint and Actuator Mapping

Mapping as printed on the sheets. Motor model, torque, speed, gear ratio and S/M/L assignment are not given by any approved source and stay TBD.

| Joint or actuator | Intended motion or axis | DOF | Proposed technology (as shown) | Baseline or optional |
|---|---|---|---|---|
| Hip abduction/adduction (each leg) | Abduction / adduction | 1 | BLDC/PMSM with gearbox | Baseline |
| Hip or thigh (each leg) | Flexion / extension (cross-section: thigh pitch) | 1 | BLDC/PMSM with gearbox | Baseline |
| Knee (each leg) | Flexion / extension (cross-section: pitch) | 1 | BLDC/PMSM with gearbox | Baseline |

Count: 3 DOF Ã 4 legs = 12 actuators; both sheets state 12. No ankle or foot actuator is drawn. The concept sheet calls the actuators Kritva S/M/L compatible; this study has not mapped any joint to S, M or L. Joint axes are taken from the sheet labels, not inferred from rendered motor orientation.

## 7. Electronics and Power

Block-level placement and interfaces as shown on the sheets; there is no wiring schematic.

| Block | What the artwork shows | Status |
|---|---|---|
| Compute | Kritva Edge on the body; the cross-section labels no other compute option | Illustrative; board dimensions TBD |
| Power distribution board | 24 V in with 5 V and 12 V rails | Illustrative; electrical requirements TBD |
| Motor drivers | Driver stack for four legs; the top section shows left and right driver blocks | Illustrative; driver selection TBD |
| Battery | Space for a battery in the body is mentioned on the concept sheet; no battery is drawn on the current cross-section | Illustrative; capacity, protection and charging TBD |
| Cooling | Not drawn on the current cross-section; thermal design TBD | UNKNOWN |
| Sensors | Optional top module with an RGB-D camera and an IMU on the camera module; USB / MIPI sensor interface | Optional; sensor selection TBD |

## 8. Cable Routing and Serviceability

Routes as labelled on the cross-section sheet. No harness design is implied.

- Left-leg and right-leg cable routing passes through the hip.
- Cables run through the hip, thigh and lower leg links; the cross-section shows carbon or aluminium links with internal routing.
- Cables are routed through leg links and body channels (concept sheet).
- Concern to investigate: long legs lengthen the cable path and raise flex-fatigue risk; not designed here.

## 9. Risks and Unknowns

1. The body mounting interface (D7) is not on the concept sheet; its loads and tolerance effects are UNKNOWN until the owner decides.
2. The static one-leg load screen gives 11.31 N·m at the upper hip-flexion pose for 7.43 kg and 11.42 N·m at the 7.50 kg rounded review mass, after the stated 1.5× factor. These are not dynamic gait, impact or continuous-duty requirements.
3. The 7.43 kg estimate exceeds the printed 5–7 kg target by 0.43 kg before the optional camera; the camera case is 7.53 kg. The 10 N·m economy reference misses the upper hip-flexion screen and is below the proposed L-role band; no actuator is selected.
4. Carbon links and composite options are named without any process, cost or supplier assessment.
5. Battery runtime and thermal behaviour in a closed body are not assessed.

## 10. Artwork Discrepancies

| ID | Discrepancy | Sheets | Status |
|---|---|---|---|
| D1 | Body size: 450 Ã 280 Ã 320 mm (concept) vs 800 Ã 380 Ã 450 mm (cross-section); overall width 520 mm vs 620 mm | Both | RESOLVED (cross-section regenerated 2026-10-31); both print 450 Ã 280 Ã 320 mm, overall 620 Ã 520 mm |
| D2 | Sheet titles: 'Agile Long-Leg' vs 'High-Performance' with advanced compute and sensing | Both | RESOLVED (cross-section regenerated 2026-10-31); titles agree, advanced suite removed |
| D3 | Compute 'Kritva Nexus' on the cross-section | Cross-section | RESOLVED (cross-section regenerated 2026-10-31); Kritva Edge only |
| D4 | Optional ankle/foot actuator on the cross-section | Cross-section | RESOLVED (cross-section regenerated 2026-10-31); removed |
| D5 | Joint naming: hip flexion/extension vs thigh pitch | Both | RESOLVED (cross-section regenerated 2026-10-31); both use hip flexion/extension |
| D6 | Weight, payload and overall length with legs appear on the concept sheet only | Concept | NOT VERIFIABLE FROM CURRENT ARTWORK |
| D7 | Body mounting interface (4 Ã M5 holes, 2 Ã Ã5 mm dowels, 'indicative concept') and a height-adjustable sensor module are on the cross-section only | Cross-section | OPEN â OWNER REVIEW |

The two sheets now agree on four legs, 3 DOF per leg, 12 actuators, body 450 Ã 280 Ã 320 mm and overall 620 Ã 520 mm. Review status: concept sheet `REVIEWED`, cross-section `REVIEWED_WITH_ISSUES` (D7) in `docs/images/ARTWORK_MANIFEST.json`. REVIEWED is not design approval.

## 11. Feasibility Activity

Week 1/2 architecture and interface evidence and Week 3/4 paper screens are linked below. All printed artwork values remain concept targets, not approved requirements.

- Architecture and configuration: `ARCHITECTURE.md`.
- Preliminary mechanical assessment, load paths, workspace/stability/stiffness/serviceability questions: `MECHANICAL_ANALYSIS.md`.
- Per-joint torque/speed screens and proposed S/M/L roles: `ACTUATOR_ANALYSIS.md`; exact ROM, axes and duty-cycle requirements remain dependent on authoritative source inputs.
- Interface inventory and conceptual Kritva platform space provisions: `INTERFACES.md`.
- Published weight target isolated from unsupported subsystem mass contributions: `MASS_BUDGET.md`.
- Conceptual sketch: `sketches/WEEK2_CONCEPT_SKETCH.svg` (not to scale; not CAD).
- DOF and calculation readiness: `calculations/WEEK2_ARCHITECTURE_CHECKS.md`.
- Source traceability: `references/SOURCE_REGISTER.md`.
- Open questions and qualitative risks: `OPEN_QUESTIONS.md`.

### Week 4 paper disposition

- **Mass and cost:** the 7.43 kg camera-excluded estimate is 0.43 kg above the printed 5–7 kg target; the optional-camera case is 7.53 kg. The ₹170,584 economy case includes the optional camera. Four 18 N·m hip-flexion upgrades raise the estimate to ₹396,885 before landed costs. See `MASS_BUDGET.md` and `COST_MODEL.md`.
- **Load screen:** the high hip-flexion cases are 11.31 N·m at 7.43 kg and 11.42 N·m at 7.50 kg after the stated 1.5× planning factor. The full-weight-on-one-leg and hip-yaw offset assumptions are conservative static sensitivities, not gait or tipping validation. See `ACTUATOR_ANALYSIS.md`, `MECHANICAL_ANALYSIS.md` and the linked calculation.
- **Paper recommendation:** do not claim the 10 N·m economy case covers the upper hip-flexion screen or satisfies the proposed L role. Resolve the target-mass gap, mounting-interface decision and dynamic requirements before any shortlist decision; no actuator or interface is selected.

The linked calculations are estimates only. No buckling, fatigue, fastener capacity, impact, gait, traction, verified stability margin, FEA, simulation, bench or physical result is claimed. Mechanical HOLD D-003 remains active.

## 12. Revision and Traceability

| Item | Value |
|---|---|
| README revision | 0.3.0 |
| Concept sheet | `docs/images/KMECH-CONCEPT-QR-04.png` |
| Cross-section sheet | `docs/images/KMECH-CROSS-SECTION-QR-04.png` |
| Manifest | `docs/images/ARTWORK_MANIFEST.json` |
| Review state | Artwork audited by Claude (round 6, 2026-10-31); owner confirmation pending. This README records what the artwork prints and does not approve any value |

## 13. Folder Contents

| File / folder | Purpose | Current status |
|---|---|---|
| `README.md` | Concept overview and study tracking | Week 4 paper disposition recorded; owner review pending |
| `REQUIREMENTS.md` | Concept requirements, assumptions and unknowns | Retain Week 1 register; update only if traceable |
| `ARCHITECTURE.md` | Configuration, dimension schedule, joints, DOF and assemblies | Updated for Week 2 |
| `MECHANICAL_ANALYSIS.md` | Load paths, workspace, stability, stiffness, serviceability | Conservative static load-sharing screen documented; no structural verification |
| `ACTUATOR_ANALYSIS.md` | Every joint's torque/speed/ROM/duty/S-M-L status | Sourced paper screens documented; exact ROM/duty requirements remain unapproved |
| `INTERFACES.md` | Mechanical, compute, power, sensors, communication and cable provisions | Concept-level inventory; detailed interfaces TBD |
| `MASS_BUDGET.md` | Mass assumptions and subsystem budget | Sourced economy/nominal/high scenarios; estimates, not measured mass |
| `COST_MODEL.md` | Preliminary cost categories | Source-linked planning scenarios; not supplier quotations |
| `OPEN_QUESTIONS.md` | Decisions, unknowns, dependencies and risks | Week 4 alternatives and owner decisions recorded |
| `calculations/` | Calculation notes | `WEEK2_ARCHITECTURE_CHECKS.md`, `CALC-QR04-01_leg_torque_screen.md`; estimates only |
| `references/` | Source register | `SOURCE_REGISTER.md` |
| `reviews/` | Concept-level review record | `WEEK2_CONCEPT_REVIEW.md`; not reviewed |
| `sketches/` | Paper sketches only | `WEEK2_CONCEPT_SKETCH.svg`; not CAD |

No `cad/` directory is permitted under HOLD D-003.

## 14. Current Assessment

**Week 4 paper state: DRAFTED / NOT_REVIEWED.** The configuration, paper load/actuator screens, mass and cost scenarios are documented in the linked files. Every artwork quantity remains `CONCEPT_TARGET`; unsupported joint ranges, speed/duty requirements, interface dimensions, battery properties and centre-of-mass values remain TBD/UNKNOWN. This summary does not change task or acceptance status.

Concept-specific configuration: Four symmetric long-leg assemblies on a central rigid body; three joints per leg: hip abduction/adduction, hip flexion/extension and knee flexion/extension. Baseline is 12 actuators. No ankle or foot actuator is in the current baseline. Feet are conceptually rubber/PU or interchangeable rubber/TPU; optional top RGB-D/IMU sensor module is height adjustable in the cross-section only. The cross-section also shows an indicative 4 Ã M5 / 2 Ã Ã5 mm dowel body mounting interface that requires owner review.

Open artwork / owner decisions: Confirm disposition of cross-section-only 4 Ã M5 / 2 Ã Ã5 mm dowel body mount.

The mechanical and actuator results are scenario screens. No buckling, fatigue, fastener capacity, impact, gait, traction, verified stability margin, thermal-duty or physical performance has been proven; budget comparison is based on estimates, not quotations.

## 15. Checkpoint Progress

| Week 4 deliverable | Status | Evidence |
|---|---|---|
| Architecture, dimensions and interfaces | DOCUMENTED; review pending | `ARCHITECTURE.md`, `INTERFACES.md` |
| CP2 contribution | DRAFTED; owner review pending | `feasibility/interns/INTERN-01/CP2_CONTRIBUTION.md` |
| Torque, speed and one-leg load screens | DRAFTED as assumption-based estimates; not validated | `ACTUATOR_ANALYSIS.md`, `MECHANICAL_ANALYSIS.md`, `calculations/CALC-QR04-01_leg_torque_screen.md` |
| Mass and cost scenarios | DOCUMENTED as estimates; not measured or quoted | `MASS_BUDGET.md`, `COST_MODEL.md` |
| Week 4 disposition and owner questions | DRAFTED; no design selection implied | `OPEN_QUESTIONS.md`, this README |
| Owner/reviewer acceptance | NOT RUN | Requires review against the exact PR commit |

## 16. Open Decisions

See `OPEN_QUESTIONS.md` for the full concept-specific decision and dependency register. Key unresolved items:

- **OWNER_DECISION:** Confirm disposition of cross-section-only 4 Ã M5 / 2 Ã Ã5 mm dowel body mount.
- **OWNER_DECISION:** Confirm whether the cross-section-only adjustable sensor module is part of the baseline and whether it carries RGB-D plus IMU.
- **TBD:** Define leg link lengths, joint offsets/frames, joint ranges, standing pose, gait geometry and foot trajectory.
- **UNKNOWN:** Define representative terrain, friction/contact, body mass distribution, payload, gait/stride, speed and duty cycle.
- **UNKNOWN:** Battery location/capacity/protection/charging; concept sheet mentions space, cross-section does not show battery.
- **UNKNOWN:** Cooling path, compute/driver envelope and actuator mounting specifications.

Exact joint ROM, coordinate frames, duty cycle, interface datums/tolerances, centre of mass and unreported geometry still require authoritative drawings or owner decisions. Cited mass, torque and cost scenarios are now documented in the linked Week 3/4 files; they remain estimates, not measured or approved design values.

## 17. HOLD D-003

Paper feasibility work only. CAD, final BOM, quotations, procurement, fabrication, assembly and physical testing remain NOT STARTED and require explicit owner decision. This template does not authorize implementation.
