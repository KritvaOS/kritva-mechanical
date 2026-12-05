# QR-02 â Standard Quadruped

| Property | Value |
|---|---|
| Document ID | KMECH-CONCEPT-QR-02 |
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

QR-02 is the reference-geometry quadruped: four legs with three DOF each (hip abduction/adduction, hip or thigh flexion/extension, knee flexion/extension) for walking, turning and basic terrain adaptation on a research and development platform. This README records both sets of printed values and decides neither. It does not approve any value.

- Concept ID: QR-02
- Concept name: Standard Quadruped
- Family: Legged
- Complexity: Medium (relative engineering category, not a validated assessment)
- Assigned intern: INTERN-01
- Assessment revision: Week 4 paper assessment drafted (PROPOSED; owner review pending)

## 2. Reference Artwork

![KMECH-CONCEPT-QR-02 â Standard Quadruped concept design](../../../docs/images/KMECH-CONCEPT-QR-02.png)

*Concept sheet: `docs/images/KMECH-CONCEPT-QR-02.png`. This is the primary configuration reference.*

![KMECH-CROSS-SECTION-QR-02 â Standard Quadruped internal structure](../../../docs/images/KMECH-CROSS-SECTION-QR-02.png)

*Cross-section sheet: `docs/images/KMECH-CROSS-SECTION-QR-02.png`. This is an illustrative internal arrangement.*

Both sheets are concept artwork (evidence type C, PROPOSED, maturity L0 as proposed in the planning discussion). They are not to scale, are not CAD, and are not engineering evidence. The earlier `.svg` sketch is superseded by these sheets.

## 3. Configuration

| Item | Value | Source |
|---|---|---|
| Robot type | Standard quadruped, four legs, rigid body (cross-section subtitle: modular body) | Concept and Cross-section |
| Legs | 4 (front-left, front-right, rear-left, rear-right) | Concept and Cross-section |
| DOF per leg | 3 (hip abduction/adduction, hip or thigh flexion/extension, knee flexion/extension) | Concept and Cross-section |
| Total leg DOF / actuators | 12 | Concept and Cross-section |
| Feet | Replaceable rubber or TPU foot pad; spike or custom feet as options; optional force sensor (cross-section) | Concept and Cross-section |
| Sensors | Optional top sensor module (RGB-D or stereo camera) on a fixed mount; concept sheet: IMU and cameras optional | Concept and Cross-section |
| Environment | Indoor and outdoor flat and uneven terrain testing | Concept |

## 4. CONCEPT_TARGET

Every value is printed on the artwork and is `CONCEPT_TARGET`: indicative, unapproved, and not a requirement. Requirements-register values stay `UNKNOWN` or `TBD` until the owner resolves them. Where the sheets disagree, both values are shown and marked `DISCREPANCY â OWNER REVIEW`; nothing is chosen by inference.

| Item | Value as printed | Source sheet | Status |
|---|---|---|---|
| Total actuators | 12 | Concept | CONCEPT_TARGET |
| Body length (L) | 350 mm | Concept and Cross-section | CONCEPT_TARGET |
| Body width (W) | 260 mm | Concept and Cross-section | CONCEPT_TARGET |
| Body height (H) | 250 mm | Concept and Cross-section | CONCEPT_TARGET |
| Overall length (with leg extension) | 520 mm | Concept | CONCEPT_TARGET |
| Overall width (with leg extension) | 480 mm | Concept and Cross-section | CONCEPT_TARGET |
| Target weight | 4 â 6 kg (est.) | Concept | CONCEPT_TARGET |
| Target payload | 0.5 â 1.0 kg (est.) | Concept | CONCEPT_TARGET |
| Supply voltage | 24 V DC (concept-level power indication, not a confirmed electrical interface) | Concept and Cross-section | CONCEPT_TARGET |
| Power rails shown inside | 24 V in; 5 V and 12 V rails | Cross-section | CONCEPT_TARGET |
| Primary use | Walking, turning, basic terrain adaptation, research and development, Kritva platform demonstration | Concept | CONCEPT_TARGET |
All dimensions, DOF and actuator counts printed on both sheets agree after the cross-section sheets were regenerated on 2026-10-31. A value printed on one sheet only names that sheet. The concept sheet's own view notes say dimensions are indicative. Items not printed on either sheet (for example joint torque, speed, stride, battery capacity, camera models) stay TBD.

## 5. Mechanical Architecture

Subsystem-level description from the sheets. Materials and mechanisms are options shown on the artwork, not selections. There is no CAD.

| Element | What the artwork shows | Status |
|---|---|---|
| Body | Rigid central chassis in aluminium or carbon with an electronics bay for Kritva Edge and power distribution | Illustrative |
| Legs | Four symmetric three-joint legs (hip abduction/adduction, hip flexion/extension, knee), each ending in a foot pad | Illustrative |
| Joint assemblies | Joint housing (aluminium or CNC) with a BLDC/PMSM motor, a harmonic or planetary gearbox, an output shaft with an absolute or incremental encoder | Illustrative |
| Leg links | Hip, thigh and lower leg links in aluminium (CNC) or 3D printed; composite options named on the concept sheet; cables through the links | Illustrative |
| Feet | Rubber or TPU pad; optional force sensor and elastomer damper | Illustrative |
| Sensor module | Optional top sensor module (RGB-D or stereo camera) on a fixed aluminium or carbon mount | Optional |

## 6. Joint and Actuator Mapping

Mapping as printed on the sheets. Motor model, torque, speed, gear ratio and S/M/L assignment are not given by any approved source and stay TBD.

| Joint or actuator | Intended motion or axis | DOF | Proposed technology (as shown) | Baseline or optional |
|---|---|---|---|---|
| Hip abduction/adduction (each leg) | Abduction / adduction | 1 | BLDC/PMSM with gearbox | Baseline |
| Hip or thigh (each leg) | Flexion / extension (cross-section: thigh pitch) | 1 | BLDC/PMSM with gearbox | Baseline |
| Knee (each leg) | Flexion / extension (cross-section: pitch) | 1 | BLDC/PMSM with gearbox | Baseline |

Count: 3 DOF Ã 4 legs = 12 actuators; both sheets state 12. The concept sheet calls the actuators Kritva S/M/L compatible; this study has not mapped any joint to S, M or L. Joint axes are taken from the sheet labels, not inferred from rendered motor orientation.

## 7. Electronics and Power

Block-level placement and interfaces as shown on the sheets; there is no wiring schematic.

| Block | What the artwork shows | Status |
|---|---|---|
| Kritva Edge (compute and control) | Board in the central body | Illustrative; board dimensions TBD |
| Power distribution board | 24 V in with 5 V and 12 V rails | Illustrative; electrical requirements TBD |
| Motor drivers | Motor driver stack for four legs | Illustrative; driver selection TBD |
| Battery | Space for a battery in the body is mentioned on the concept sheet; no battery is drawn on the current cross-section | Illustrative; capacity, protection and charging TBD |
| Cooling | Not drawn on the current cross-section; thermal design TBD | UNKNOWN |
| Sensors | Optional top module with an RGB-D or stereo camera; the concept sheet says IMU and cameras are optional | Optional; sensor selection TBD |

## 8. Cable Routing and Serviceability

Routes as labelled on the cross-section sheet. No harness design is implied.

- Left-leg and right-leg cable routing passes through the hip.
- Cables run through the hip, thigh and lower leg links to each joint.
- Cables are routed through leg links and body channels (concept sheet).
- Concern to investigate: the abduction hip adds twist on top of bend at the hip cable passage; this is not designed here.

## 9. Risks and Unknowns

1. Static actuator screens now exist at the 6.30 kg budget mass: the 1.5× hip-flexion range is 6.49–8.34 N·m, hip abduction/yaw 1.65–2.47 N·m and knee flexion 2.89–4.34 N·m. The 10 N·m economy reference clears these modeled static loads but is below the proposed L-role continuous band; gait, impact, speed and thermal duty are not validated.
2. Leg geometry: link lengths, joint offsets and workspace are not specified; the 'balanced leg geometry' claim is unverified.
3. Battery runtime and thermal behaviour in a closed body are not assessed.
4. Foot-ground contact (traction, impact) is not assessed.

## 10. Artwork Discrepancies

| ID | Discrepancy | Sheets | Status |
|---|---|---|---|
| D1 | Body size: 350 Ã 260 Ã 250 mm (concept) vs 600 Ã 350 Ã 400 mm (cross-section); overall width 480 mm vs 500 mm | Both | RESOLVED (cross-section regenerated 2026-10-31); both print 350 Ã 260 Ã 250 mm, overall 520 Ã 480 mm |
| D2 | Sheet titles: 'Standard Quadruped' vs 'Advanced' with an advanced sensor suite | Both | RESOLVED (cross-section regenerated 2026-10-31); the advanced suite is removed |
| D3 | Sensors: the concept says IMU and cameras optional; the cross-section shows a camera only | Both | OPEN |
| D4 | Joint naming: hip flexion/extension vs thigh pitch | Both | RESOLVED (cross-section regenerated 2026-10-31); both use hip flexion/extension |
| D5 | Weight, payload and overall length with legs appear on the concept sheet only | Concept | NOT VERIFIABLE FROM CURRENT ARTWORK |

The two sheets now agree on four legs, 3 DOF per leg, 12 actuators, body 350 Ã 260 Ã 250 mm and overall 520 Ã 480 mm. Review status: concept sheet `REVIEWED`, cross-section `REVIEWED` in `docs/images/ARTWORK_MANIFEST.json`; D3 is a difference in optional sensors, not an error. REVIEWED is not design approval.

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

- **Mass and cost:** the 6.30 kg camera-excluded estimate is 0.30 kg above the printed 4–6 kg target; the optional-camera case is 6.40 kg. The ₹166,503 economy estimate includes the optional camera; the role-aligned 18 N·m L-axis scenario is ₹1,138,605 before landed costs. See `MASS_BUDGET.md` and `COST_MODEL.md`.
- **Load screen:** the torque model assigns the full robot weight to one leg as a conservative static comparison, not a gait or stability result. The upper hip-flexion case is 8.34 N·m after the stated 1.5× planning factor. See `ACTUATOR_ANALYSIS.md`, `MECHANICAL_ANALYSIS.md` and the linked calculation.
- **Paper recommendation:** resolve the mass-target gap and the mismatch between the 10 N·m load-only candidate and the proposed L role before any shortlist decision. Link lengths, actual joint offsets, support geometry, gait/impact and thermal duty remain open; no actuator is selected.

The linked calculations are estimates only. No strength, deflection, verified stability margin, FEA, simulation, bench or physical result is claimed. Mechanical HOLD D-003 remains active.

## 12. Revision and Traceability

| Item | Value |
|---|---|
| README revision | 0.3.0 |
| Concept sheet | `docs/images/KMECH-CONCEPT-QR-02.png` |
| Cross-section sheet | `docs/images/KMECH-CROSS-SECTION-QR-02.png` |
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
| `calculations/` | Calculation notes | `WEEK2_ARCHITECTURE_CHECKS.md`, `CALC-QR02-01_leg_torque.md`; estimates only |
| `references/` | Source register | `SOURCE_REGISTER.md` |
| `reviews/` | Concept-level review record | `WEEK2_CONCEPT_REVIEW.md`; not reviewed |
| `sketches/` | Paper sketches only | `WEEK2_CONCEPT_SKETCH.svg`; not CAD |

No `cad/` directory is permitted under HOLD D-003.

## 14. Current Assessment

**Week 4 paper state: DRAFTED / NOT_REVIEWED.** The configuration, paper load/actuator screens, mass and cost scenarios are documented in the linked files. Every artwork quantity remains `CONCEPT_TARGET`; unsupported joint ranges, speed/duty requirements, interface dimensions and centre-of-mass values remain TBD/UNKNOWN. This summary does not change task or acceptance status.

Concept-specific configuration: Four-legged robot with a central rigid/modular body and four symmetric three-joint legs. Each leg has hip abduction/adduction, hip flexion/extension and knee flexion/extension. Each leg ends in a replaceable foot pad; alternative feet and optional force-sensing/damping are not baseline selections. A top sensor module is optional. The concept sheet describes optional IMU/cameras; cross-section details differ and remain open.

Open artwork / owner decisions: Confirm intended sensor baseline among IMU, camera/RGB-D or stereo, and whether foot force sensing is included.

The mechanical and actuator results are scenario screens. No strength, deflection, verified stability margin, gait, collision, thermal-duty or physical performance has been proven; budget comparison is based on estimates, not quotations.

## 15. Checkpoint Progress

| Week 4 deliverable | Status | Evidence |
|---|---|---|
| Architecture, dimensions and interfaces | DOCUMENTED; review pending | `ARCHITECTURE.md`, `INTERFACES.md` |
| CP2 contribution | DRAFTED; owner review pending | `feasibility/interns/INTERN-01/CP2_CONTRIBUTION.md` |
| Torque, speed and one-leg load screens | DRAFTED as assumption-based estimates; not validated | `ACTUATOR_ANALYSIS.md`, `MECHANICAL_ANALYSIS.md`, `calculations/CALC-QR02-01_leg_torque.md` |
| Mass and cost scenarios | DOCUMENTED as estimates; not measured or quoted | `MASS_BUDGET.md`, `COST_MODEL.md` |
| Week 4 disposition and owner questions | DRAFTED; no design selection implied | `OPEN_QUESTIONS.md`, this README |
| Owner/reviewer acceptance | NOT RUN | Requires review against the exact PR commit |

## 16. Open Decisions

See `OPEN_QUESTIONS.md` for the full concept-specific decision and dependency register. Key unresolved items:

- **OWNER_DECISION:** Confirm intended sensor baseline among IMU, camera/RGB-D or stereo, and whether foot force sensing is included.
- **TBD:** Define link lengths, joint offsets/frames, joint ranges, nominal body pose, foot positions and ground clearance.
- **UNKNOWN:** Representative standing, lifted-leg and simple walking support poses; stride, terrain, payload position, speed and duty cycle.
- **UNKNOWN:** Ground-contact friction, footpad properties, impact and compliant/damper parameters.
- **UNKNOWN:** Battery capacity/protection/charging and thermal path; battery space is mentioned in concept sheet but not drawn on cross-section.
- **UNKNOWN:** Actuator variant mass/envelope/mounting and source revision for each joint.

Exact joint ROM, coordinate frames, duty cycle, interface datums/tolerances, centre of mass and unreported geometry still require authoritative drawings or owner decisions. Cited mass, torque and cost scenarios are now documented in the linked Week 3/4 files; they remain estimates, not measured or approved design values.

## 17. HOLD D-003

Paper feasibility work only. CAD, final BOM, quotations, procurement, fabrication, assembly and physical testing remain NOT STARTED and require explicit owner decision. This template does not authorize implementation.
