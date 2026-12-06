# DA-01 â Fixed Tabletop Dual-Arm

| Property | Value |
|---|---|
| Document ID | KMECH-CONCEPT-DA-01 |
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

DA-01 is the simplest dual-arm concept in the study: two 3-DOF arms on a compact fixed tabletop base, intended for pick-and-place, object transfer and Kritva platform demonstration. It is the low-complexity reference against which the other dual-arm concepts are compared. This README records what the two artwork sheets print and what the intern must investigate; it does not approve any value.

- Concept ID: DA-01
- Concept name: Fixed Tabletop Dual-Arm
- Family: Dual-arm
- Complexity: Low (relative engineering category, not a validated assessment)
- Assigned intern: INTERN-01
- Assessment revision: Week 4 paper assessment drafted (PROPOSED; owner review pending)

## 2. Reference Artwork

![KMECH-CONCEPT-DA-01 â Fixed Tabletop Dual-Arm concept design](../../../docs/images/KMECH-CONCEPT-DA-01.png)

*Concept sheet: `docs/images/KMECH-CONCEPT-DA-01.png`. This is the primary configuration reference.*

![KMECH-CROSS-SECTION-DA-01 â Fixed Tabletop Dual-Arm internal structure](../../../docs/images/KMECH-CROSS-SECTION-DA-01.png)

*Cross-section sheet: `docs/images/KMECH-CROSS-SECTION-DA-01.png`. This is an illustrative internal arrangement.*

Both sheets are concept artwork (evidence type C, PROPOSED, maturity L0 as proposed in the planning discussion). They are not to scale, are not CAD, and are not engineering evidence. The earlier `.svg` sketch is superseded by these sheets.

## 3. Configuration

| Item | Value | Source |
|---|---|---|
| Robot type | Dual-arm, fixed base (tabletop) | Concept |
| Arms | 2 (left and right, symmetric) | Concept |
| DOF per arm | 3 (shoulder, elbow, wrist) | Concept |
| Total arm DOF | 6 | Concept and Cross-section |
| Gripper | 2-finger, parallel; optional servo or BLDC actuation; may be passive | Concept and Cross-section |
| Base | Fixed base plate with central electronics base; no mobility | Concept |

## 4. CONCEPT_TARGET

Every value is printed on the artwork and is `CONCEPT_TARGET`: indicative, unapproved, and not a requirement. Requirements-register values stay `UNKNOWN` or `TBD` until the owner resolves them. Where the sheets disagree, both values are shown and marked `DISCREPANCY â OWNER REVIEW`; nothing is chosen by inference.

| Item | Value as printed | Source sheet | Status |
|---|---|---|---|
| Total actuators | 6 (optional 2 gripper actuators) | Concept | CONCEPT_TARGET |
| Base dimensions (W Ã D) | 300 mm Ã 250 mm | Concept and Cross-section | CONCEPT_TARGET |
| Overall width (arm to arm) | 700 mm | Concept and Cross-section | CONCEPT_TARGET |
| Overall height | 400 mm | Concept and Cross-section | CONCEPT_TARGET |
| Arm reach (each side) | 350 mm (shoulder to gripper) | Concept | CONCEPT_TARGET |
| Total reach (left to right) | 700 mm | Concept | CONCEPT_TARGET |
| Target payload (each arm) | 0.1 â 0.2 kg (est.) | Concept | CONCEPT_TARGET |
| Target weight | 5 â 8 kg (est.) | Concept | CONCEPT_TARGET |
| Supply voltage | 24 V DC (concept-level power indication, not a confirmed electrical interface) | Concept | CONCEPT_TARGET |
| Power rails shown inside | 24 V in; 5 V and 12 V rails | Cross-section | CONCEPT_TARGET |
| Primary use | Pick-and-place, object transfer, Kritva platform demonstration, research and development | Concept | CONCEPT_TARGET |
| Torso width | 300 mm | Cross-section | CONCEPT_TARGET; not printed on the concept sheet â OWNER REVIEW |
All dimensions, DOF and actuator counts printed on both sheets agree after the cross-section sheets were regenerated on 2026-10-31. A value printed on one sheet only names that sheet. The concept sheet's own view notes say dimensions are indicative. Items not printed on either sheet (for example joint torque, speed, stride, battery capacity, camera models) stay TBD.

## 5. Mechanical Architecture

Subsystem-level description from the sheets. Materials and mechanisms are options shown on the artwork, not selections. There is no CAD.

| Element | What the artwork shows | Status |
|---|---|---|
| Base plate | Fixed mounting plate, aluminium or steel; optional rubber feet | Illustrative |
| Central base and torso | Enclosure on the base plate holding the electronics; the arms mount on its two sides | Illustrative |
| Arm links | Aluminium, CNC machined or 3D printed (concept sheet design feature 4) | Illustrative |
| Joint assemblies | Joint housing (aluminium or CNC) holding a BLDC/PMSM motor, a gearbox (harmonic or planetary shown), an output shaft with an absolute or incremental encoder; modular joints with common mounting interfaces (design feature 5) | Illustrative |
| Grippers | Two-finger linkage on a gripper mount; optional servo or BLDC motor; optional force sensor; rubber or TPU finger pads | Illustrative |
| Camera mast | Optional height-adjustable mast carrying an RGB-D or stereo camera, with a mast mount in aluminium or CNC | Optional; adjustability is on the cross-section only |

## 6. Joint and Actuator Mapping

Mapping as printed on the sheets. Motor model, torque, speed, gear ratio and S/M/L assignment are not given by any approved source and stay TBD.

| Joint or actuator | Intended motion or axis | DOF | Proposed technology (as shown) | Baseline or optional |
|---|---|---|---|---|
| Shoulder (each arm) | Yaw / rotation (both sheets) | 1 | BLDC/PMSM with gearbox | Baseline |
| Elbow (each arm) | Flexion / extension, labelled pitch on the cross-section. Same motion likely; confirm axis convention | 1 | BLDC/PMSM with gearbox | Baseline |
| Wrist (each arm) | Rotation / pitch (concept labels); pitch (cross-section and view notes) | 1 | BLDC/PMSM with gearbox | Baseline |
| Gripper (each arm) | Parallel two-finger open and close | 0 (counted separately) | Servo or BLDC, as shown | Optional |

Count: 6 baseline arm actuators (3 DOF Ã 2 arms); up to 2 optional gripper actuators, one per gripper, if powered grippers are selected; 6 baseline, 8 if both are actuated. The cross-section's servo or BLDC gripper drawing is an illustrative implementation and does not put gripper actuation in the baseline. Gripper type and actuator selection are TBD. The concept sheet calls the actuators Kritva S/M/L compatible; this study has not mapped any joint to S, M or L.

## 7. Electronics and Power

Block-level placement and interfaces as shown on the sheets; there is no wiring schematic.

| Block | What the artwork shows | Status |
|---|---|---|
| Kritva Edge (compute and control) | Board mounted inside the central enclosure | Illustrative; board dimensions TBD |
| Power distribution board | Inside the enclosure; 24 V input with 5 V and 12 V rails | Illustrative; electrical requirements TBD |
| Motor drivers | Left-arm and right-arm driver stacks inside the enclosure | Illustrative; driver selection TBD |
| Sensors | Optional camera and sensor mount (RGB-D or stereo); the concept sheet also mentions mounting space for an IMU | Optional; sensor selection TBD |
| Communication | Cable routing for USB, Ethernet and power is labelled on the camera mast; no fieldbus is shown | TBD |

## 8. Cable Routing and Serviceability

Routes as labelled on the cross-section sheet. No harness design is implied.

- Left-arm and right-arm cables pass through the shoulders.
- Cables run through the arm links and joints to the wrist and gripper.
- Base cable routing passes through the base plate.
- The camera mast carries internal USB, Ethernet and power cabling.
- Concern to investigate: cable bend, twist and pinch across the shoulder, elbow and wrist, and service access to the enclosure.

## 9. Risks and Unknowns

1. Torso width (cross-section only) and wrist terminology remain owner decisions (D3, D4); size-dependent conclusions remain conditional.
2. Reach and width: the concept sheet prints 350 mm reach per side, 700 mm total reach and 700 mm overall width with a 300 mm base. These cannot describe the same arm posture without a stated pose. This is an observation by the author of this README, not a verified finding; the intern should establish the pose each number refers to.
3. Tabletop support has an optimistic static screen, not a pass: at 6.33 kg and a 250 mm footprint depth, the centered-mass restoring moment is 7.76 N·m; two fully extended conditional shoulder-pitch branches produce 4.99 N·m combined. Actual arm/base centre of mass, clamp condition and acceleration remain unresolved.
4. Joint torque/speed screens now exist. The conditional shoulder-pitch branch is 4.77 N·m at the stated 1.5× screen; the 10 N·m Makiina reference clears that modeled load, while the 4 N·m HEBI T5-4 does not. No actuator is selected, and S/M/L role, speed, thermal duty and range compatibility are not established.
5. Cable routing through three joints per arm, and thermal management of enclosed drivers: UNKNOWN.
6. Weight 5 â 8 kg (est.) and payload 0.1 â 0.2 kg are printed targets with no stated basis.
7. Gripper actuation, force sensing and camera arrangement are optional and undecided.

## 10. Artwork Discrepancies

| ID | Discrepancy | Sheets | Status |
|---|---|---|---|
| D1 | Overall arm-to-arm width: 700 mm (concept) vs 800 mm (cross-section) | Both | RESOLVED (cross-section regenerated 2026-10-31); both sheets now print 700 mm |
| D2 | Shoulder joint axis: yaw / rotation (concept) vs pitch (cross-section) | Both | RESOLVED (cross-section regenerated 2026-10-31); both sheets now show shoulder yaw |
| D3 | Torso width 300 mm is printed on the cross-section only | Cross-section | OPEN â OWNER REVIEW |
| D4 | Wrist terminology: the concept labels the wrist rotation / pitch while the cross-section and view notes say wrist pitch; one DOF per wrist is counted on both | Both | OPEN |
| D5 | Camera mast is height adjustable on the cross-section; the concept sheet does not say | Both | NOT VERIFIABLE FROM CURRENT ARTWORK |

After the regeneration the two sheets agree on width 700 mm, height 400 mm, base 300 mm Ã 250 mm, reach 350 mm, 3 DOF per arm, 6 actuators, a fixed base and the joint sequence. Review status: concept sheet `REVIEWED_WITH_ISSUES` (D4), cross-section `REVIEWED_WITH_ISSUES` (D3) in `docs/images/ARTWORK_MANIFEST.json`. REVIEWED is not design approval.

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

- **Mass and cost:** the 6.33 kg central estimate is within the printed 5–8 kg target, while the 4.53/8.74 kg low/high scenarios straddle it. The ₹112,773 central cost case includes the optional camera/mast and two demonstration gripper kits; it is not a bare baseline and excludes foreign shipping/customs. See `MASS_BUDGET.md` and `COST_MODEL.md`.
- **Load screen:** the 4.77 N·m conditional shoulder-pitch result and 7.76 N·m optimistic support-edge result are assumption-based comparisons, not structural or stability validation. See `ACTUATOR_ANALYSIS.md` and `MECHANICAL_ANALYSIS.md`.
- **Paper recommendation:** keep the concept unresolved for owner review until the wrist axis, torso-width status, reach pose/datum and tabletop support/centre-of-mass assumptions are settled. Do not infer design approval or rank it from these screens.

The linked calculations are estimates only. No strength, deflection, verified stability margin, FEA, simulation, bench or physical result is claimed. Mechanical HOLD D-003 remains active.

## 12. Revision and Traceability

| Item | Value |
|---|---|
| README revision | 0.3.0 |
| Concept sheet | `docs/images/KMECH-CONCEPT-DA-01.png` |
| Cross-section sheet | `docs/images/KMECH-CROSS-SECTION-DA-01.png` |
| Manifest | `docs/images/ARTWORK_MANIFEST.json` |
| Review state | Artwork audited by Claude (round 6, 2026-10-31); owner confirmation pending. This README records what the artwork prints and does not approve any value |

## 13. Folder Contents

| File / folder | Purpose | Current status |
|---|---|---|
| `README.md` | Concept overview and study tracking | Week 4 paper disposition recorded; owner review pending |
| `REQUIREMENTS.md` | Concept requirements, assumptions and unknowns | Retain Week 1 register; update only if traceable |
| `ARCHITECTURE.md` | Configuration, dimension schedule, joints, DOF and assemblies | Updated for Week 2 |
| `MECHANICAL_ANALYSIS.md` | Load paths, workspace, stability, stiffness, serviceability | Static scenario screen documented; no structural verification |
| `ACTUATOR_ANALYSIS.md` | Every joint's torque/speed/ROM/duty/S-M-L status | Sourced paper screens documented; exact ROM/duty requirements remain unapproved |
| `INTERFACES.md` | Mechanical, compute, power, sensors, communication and cable provisions | Concept-level inventory; detailed interfaces TBD |
| `MASS_BUDGET.md` | Mass assumptions and subsystem budget | Sourced economy/nominal/high scenarios; estimates, not measured mass |
| `COST_MODEL.md` | Preliminary cost categories | Source-linked planning scenarios; not supplier quotations |
| `OPEN_QUESTIONS.md` | Decisions, unknowns, dependencies and risks | Week 4 alternatives and owner decisions recorded |
| `calculations/` | Calculation notes | `WEEK2_ARCHITECTURE_CHECKS.md`, `CALC-DA01-01_joint_torque.md`; estimates only |
| `references/` | Source register | `SOURCE_REGISTER.md` |
| `reviews/` | Concept-level review record | `WEEK2_CONCEPT_REVIEW.md`; not reviewed |
| `sketches/` | Paper sketches only | `WEEK2_CONCEPT_SKETCH.svg`; not CAD |

No `cad/` directory is permitted under HOLD D-003.

## 14. Current Assessment

**Week 4 paper state: DRAFTED / NOT_REVIEWED.** The configuration, paper load/actuator screens, mass and cost scenarios are documented in the linked files. Every artwork quantity remains `CONCEPT_TARGET`; unsupported joint ranges, speed/duty requirements, interface dimensions and centre-of-mass values remain TBD/UNKNOWN. This summary does not change task or acceptance status.

Concept-specific configuration: Two symmetric 3-DOF arms mounted on opposite sides of a fixed central base/torso enclosure and base plate. The central enclosure contains the conceptual compute, power-distribution and left/right motor-driver blocks. There is no mobile base. Two-finger parallel grippers are optional and may be passive or powered; powered-gripper motion is not part of the six-actuator baseline. The cross-section shows an optional adjustable camera mast; its inclusion in the baseline is not authorized.

Open artwork / owner decisions: Confirm wrist axis: rotation, pitch, or another explicitly defined axis/frame.

The mechanical and actuator results are scenario screens. No strength, deflection, verified stability margin, gait, collision, thermal-duty or physical performance has been proven; budget comparison is based on estimates, not quotations.

## 15. Checkpoint Progress

| Week 4 deliverable | Status | Evidence |
|---|---|---|
| Architecture, dimensions and interfaces | DOCUMENTED; review pending | `ARCHITECTURE.md`, `INTERFACES.md` |
| CP2 contribution | DRAFTED; owner review pending | `feasibility/interns/INTERN-01/CP2_CONTRIBUTION.md` |
| Torque, speed and static support screens | DRAFTED as assumption-based estimates; not validated | `ACTUATOR_ANALYSIS.md`, `MECHANICAL_ANALYSIS.md`, `calculations/CALC-DA01-01_joint_torque.md` |
| Mass and cost scenarios | DOCUMENTED as estimates; not measured or quoted | `MASS_BUDGET.md`, `COST_MODEL.md` |
| Week 4 disposition and owner questions | DRAFTED; no design selection implied | `OPEN_QUESTIONS.md`, this README |
| Owner/reviewer acceptance | NOT RUN | Requires review against the exact PR commit |

## 16. Open Decisions

See `OPEN_QUESTIONS.md` for the full concept-specific decision and dependency register. Key unresolved items:

- **OWNER_DECISION:** Confirm wrist axis: rotation, pitch, or another explicitly defined axis/frame.
- **OWNER_DECISION:** Confirm whether cross-section-only 300 mm torso width and adjustable mast belong to the study baseline.
- **TBD:** Define the pose, datum and measurement method for 350 mm reach per side, 700 mm total reach and 700 mm overall width.
- **UNKNOWN:** Arm link lengths, joint offsets, axis frames, joint limits/ranges, payload location, speed and duty cycle.
- **UNKNOWN:** Tabletop support condition, friction, fastener/fixture assumptions and allowed overturning/sliding margin.
- **OWNER_DECISION:** Confirm passive versus powered grippers and the intended optional sensor/mast configuration.

Exact joint ROM, coordinate frames, duty cycle, interface datums/tolerances, centre of mass and unreported geometry still require authoritative drawings or owner decisions. Cited mass, torque and cost scenarios are now documented in the linked Week 3/4 files; they remain estimates, not measured or approved design values.

## 17. HOLD D-003

Paper feasibility work only. CAD, final BOM, quotations, procurement, fabrication, assembly and physical testing remain NOT STARTED and require explicit owner decision. This template does not authorize implementation.
