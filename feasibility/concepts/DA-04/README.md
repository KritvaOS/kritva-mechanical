# DA-04 â Advanced Dual-Arm

| Property | Value |
|---|---|
| Document ID | KMECH-CONCEPT-DA-04 |
| Repository | `KritvaOS/kritva-mechanical` |
| Document Type | Concept Overview |
| Status | PROPOSED |
| Owner | Dinesh |
| Assigned Intern | INTERN-01 |
| Version | 0.3.2 |
| Last Updated | 2026-12-05 |
| Authority | Feasibility study; subject to owner review |
| Related Documents | `feasibility/STUDY_PLAN.md`, `feasibility/REQUIREMENTS_REGISTER.md`, `docs/images/ARTWORK_MANIFEST.json`, `REQUIREMENTS.md`, `ARCHITECTURE.md` |


## 1. Purpose and Scope

It is the largest and heaviest dual-arm concept in the study. It supersedes the earlier one-line study-plan definition of DA-04 (two 5-DOF arms); the owner approved the 4-DOF definition as the study baseline on 2026-10-31.

- Concept ID: DA-04
- Concept name: Humanoid Mobile Dual-Arm
- Family: Dual-arm
- Complexity: High (relative engineering category, not a validated assessment)
- Assigned intern: INTERN-01
- Assessment revision: Week 4 paper assessment drafted (PROPOSED; owner review pending)

## 2. Reference Artwork

![KMECH-CONCEPT-DA-04 â Humanoid Mobile Dual-Arm concept design](../../../docs/images/KMECH-CONCEPT-DA-04.png)

*Concept sheet: `docs/images/KMECH-CONCEPT-DA-04.png`. This is the primary configuration reference.*

![KMECH-CROSS-SECTION-DA-04 â Humanoid Mobile Dual-Arm internal structure](../../../docs/images/KMECH-CROSS-SECTION-DA-04.png)

*Cross-section sheet: `docs/images/KMECH-CROSS-SECTION-DA-04.png`. This is an illustrative internal arrangement.*

Both sheets are concept artwork (evidence type C, PROPOSED, maturity L0 as proposed in the planning discussion). They are not to scale, are not CAD, and are not engineering evidence. The earlier `.svg` sketch is superseded by these sheets.

## 3. Configuration

| Item | Value | Source |
|---|---|---|
| Robot type | Humanoid mobile dual-arm: fixed torso with head on a differential-drive base | Concept and Cross-section |
| Arms | 2 (left and right, symmetric) | Concept and Cross-section |
| DOF per arm | 4 (shoulder yaw, shoulder pitch, elbow pitch, wrist pitch) | Concept and Cross-section |
| Arm DOF | 8 | Concept and Cross-section |
| Base DOF | 2 (differential drive, one drive channel per side) | Concept and Cross-section |
| Total DOF / actuators | 10 (8 arm + 2 base); grippers not counted | Concept and Cross-section |
| Gripper | 2-finger; optional servo or BLDC; may be passive | Concept and Cross-section |
| Head / sensors | Head with an RGB-D or stereo camera, fixed, no pan DOF (cross-section: "Fixed, No Pan DOF") | Concept and Cross-section |
| Future path | Upgrade path to 5-DOF arms and an advanced mobile base is printed on the concept sheet as a design feature; it is not part of the study baseline | Concept |

## 4. CONCEPT_TARGET

Every value is printed on the artwork and is `CONCEPT_TARGET`: indicative, unapproved, and not a requirement. Requirements-register values stay `UNKNOWN` or `TBD` until the owner resolves them. Where the sheets disagree, both values are shown and marked `DISCREPANCY â OWNER REVIEW`; nothing is chosen by inference.

| Item | Value as printed | Source sheet | Status |
|---|---|---|---|
| Total actuators | 10 (8 arm + 2 base) | Concept | CONCEPT_TARGET |
| Overall width (arm to arm) | 1200 mm | Concept and Cross-section | CONCEPT_TARGET |
| Overall width (shoulder to shoulder) | 600 mm | Concept | CONCEPT_TARGET |
| Total reach (left to right) | 1200 mm | Concept | CONCEPT_TARGET |
| Torso width | 400 mm | Concept | CONCEPT_TARGET |
| Base dimensions (W Ã L) | 500 mm Ã 600 mm | Concept and Cross-section | CONCEPT_TARGET |
| Overall height | 1200 mm (with head) | Concept and Cross-section | CONCEPT_TARGET |
| Arm reach (each side) | 450 mm (shoulder to gripper) | Concept | CONCEPT_TARGET |
| Target payload (each arm) | 0.5 â 1.0 kg (est.) | Concept | CONCEPT_TARGET |
| Target weight | 25 â 35 kg (est.) | Concept | CONCEPT_TARGET |
| Supply voltage | 24 V DC (concept-level power indication, not a confirmed electrical interface) | Concept and Cross-section | CONCEPT_TARGET |
| Battery | Not drawn or labelled on either sheet; chemistry and capacity UNKNOWN | â | NOT VERIFIABLE FROM CURRENT ARTWORK |
| Power rails shown inside | 24 V in; 5 V and 12 V rails | Cross-section | CONCEPT_TARGET |
| Primary use | Mobile manipulation, pick-and-place, inspection, teleoperation, Kritva platform demonstration | Concept | CONCEPT_TARGET |
All dimensions, DOF and actuator counts printed on both sheets agree after the cross-section sheets were regenerated on 2026-10-31. A value printed on one sheet only names that sheet. The concept sheet's own view notes say dimensions are indicative. Items not printed on either sheet (for example joint torque, speed, stride, battery capacity, camera models) stay TBD.

## 5. Mechanical Architecture

Subsystem-level description from the sheets. Materials and mechanisms are options shown on the artwork, not selections. There is no CAD.

| Element | What the artwork shows | Status |
|---|---|---|
| Mobile base | Differential-drive chassis with four drive wheels (left pair and right pair), two driven channels (one per side, each driving a wheel pair), 2 DOF in total; no battery is drawn | Illustrative |
| Wheel drive | BLDC motor with encoder per side, optional gearbox, wheel hub and rubber tyre | Illustrative |
| Torso | Humanoid upper body; electronics bay with Kritva Edge and power distribution; torso frame in aluminium or carbon; cable routing through the torso | Illustrative |
| Shoulders | Two joints per shoulder: yaw or rotation, then pitch; 600 mm shoulder spacing on the concept sheet | Illustrative |
| Arm links | Aluminium, CNC machined or 3D printed; composite options named on the concept sheet | Illustrative |
| Joint assemblies | Joint housing (aluminium or CNC) with a BLDC/PMSM motor, a harmonic or planetary gearbox, an output shaft with an absolute or incremental encoder, and a timing belt where used | Illustrative |
| Grippers | Two-finger linkage on a gripper mount; optional servo or BLDC; optional force sensor; rubber or TPU finger pads | Illustrative |
| Head | Fixed head with a camera on a camera mount; no pan axis (cross-section label: "Fixed, No Pan DOF") | Illustrative; D8 resolved |

## 6. Joint and Actuator Mapping

Mapping as printed on the sheets. Motor model, torque, speed, gear ratio and S/M/L assignment are not given by any approved source and stay TBD.

| Joint or actuator | Intended motion or axis | DOF | Proposed technology (as shown) | Baseline or optional |
|---|---|---|---|---|
| Shoulder yaw (each arm) | Yaw / rotation | 1 | BLDC/PMSM with gearbox | Baseline |
| Shoulder pitch (each arm) | Pitch | 1 | BLDC/PMSM with gearbox | Baseline |
| Elbow (each arm) | Pitch | 1 | BLDC/PMSM with gearbox | Baseline |
| Wrist (each arm) | Pitch | 1 | BLDC/PMSM with gearbox | Baseline |
| Left wheel pair | Drive (rotation) | 1 | BLDC with encoder (cross-section labels DC BLDC), optional gearbox | Baseline |
| Right wheel pair | Drive (rotation) | 1 | BLDC with encoder, optional gearbox | Baseline |
| Gripper (each arm) | Parallel two-finger open and close | 0 (counted separately) | Optional servo or BLDC, as shown | Optional |
| Head pan | None | 0 (not counted in the 10 actuators) | â | Excluded from the baseline; D8 resolved on the cross-section |

Count: 8 arm actuators (4 DOF Ã 2 arms) plus 2 base actuators = 10, as both sheets state. Gripper actuation is optional and not counted; its type and count are TBD. The head is not counted as a DOF on either sheet. The concept sheet calls the actuators Kritva S/M/L compatible; this study has not mapped any joint to S, M or L. Joint axes are taken from the sheet labels, not inferred from rendered motor orientation.

## 7. Electronics and Power

Block-level placement and interfaces as shown on the sheets; there is no wiring schematic.

| Block | What the artwork shows | Status |
|---|---|---|
| Kritva Edge (compute and control) | Board in the torso electronics enclosure | Illustrative; board dimensions TBD |
| Power distribution board | 24 V in with 5 V and 12 V rails | Illustrative; electrical requirements TBD |
| Motor drivers | Arm motor drivers (left and right) in the torso; base drivers (left-side and right-side drive) in the base | Illustrative; driver selection TBD |
| Battery | Not drawn on the current sheets | Capacity, chemistry, protection and charging UNKNOWN; sizing is not part of this study |
| I/O interfaces | Ethernet, USB and GPIO are labelled in the torso section | Illustrative; interface list TBD |
| Sensors | Head camera (RGB-D or stereo) and an IMU on the torso (cross-section); camera, IMU and LiDAR space mentioned on the concept sheet | Optional; sensor selection TBD |

## 8. Cable Routing and Serviceability

Routes as labelled on the cross-section sheet. No harness design is implied.

- Left-arm and right-arm cables pass through the shoulders.
- Cables run through the arm links to the wrist and gripper.
- Cable routing runs through the torso to the base.
- Concern to investigate: the torso-to-base path is a cable crossing point on a moving base; strain relief and connector retention are not designed here.
- Concern to investigate: eight arm joints with two at each shoulder plus a moving base compound bend, twist and strain problems.

## 9. Risks and Unknowns

1. Overall size is the concept sheet's 1200 mm Ã 1200 mm; the head pan (D8) is excluded from the baseline and is no longer drawn, so the baseline count is 10.
2. Static tip sensitivity is screened, not passed: at 30 kg with the whole-mass centre of mass assumed at the centre of a 600 mm wheelbase, the restoring moment is 88.29 N·m. Two symmetric 1 kg extended-arm branches sum to 13.81 N·m in that simplified case; actual COM, slope, acceleration and wheel contact remain unverified.
3. The 1.0 kg / 450 mm shoulder case is 14.64 N·m at the stated 1.5× screen. The 10 N·m 24 V economy reference does not clear it; an 18 N·m 48 V candidate clears the modeled torque but changes the power direction and is not selected.
4. Battery sizing, runtime, protection and charging are not specified. No battery safety assessment is made in this study.
5. Packaging inside the torso and base is not assessed.
6. Printed weight and payload targets have no stated basis.

## 10. Artwork Discrepancies

| ID | Discrepancy | Sheets | Status |
|---|---|---|---|
| D1 | Principal dimensions: width 1200 mm vs 800 mm, height 1200 mm vs 650 mm, base 500 mm Ã 600 mm vs 400 mm Ã 450 mm | Both | RESOLVED (cross-section regenerated 2026-10-31); both sheets print 1200 / 1200 / 500 Ã 600 |
| D2 | Torso width 400 mm appeared on the concept sheet only | Both | RESOLVED (cross-section regenerated 2026-10-31); both sheets print 400 mm |
| D3 | Sensor arrangement: head (concept) vs three-camera mast with vision compute (cross-section) | Both | RESOLVED (cross-section regenerated 2026-10-31); cross-section now shows a head camera |
| D4 | Study-plan definition: STUDY_PLAN.md described DA-04 as two 5-DOF arms; both sheets show 4 DOF per arm. STUDY_PLAN.md now carries the 4-DOF definition as the baseline | Study plan | RESOLVED (owner decision 2026-10-31): redefinition approved |
| D5 | Wheel arrangement: two-DOF differential drive versus four wheels drawn | Both | RESOLVED (cross-section regenerated 2026-10-31); both sheets show four drive wheels as a left pair and a right pair, 2 DOF in total; one drive channel per side drives each pair (owner decision 2026-10-31) |
| D6 | Torso mount labelled 'Rotary/Fixed' | Cross-section | RESOLVED (cross-section regenerated 2026-10-31); the label is no longer on the cross-section |
| D7 | Reach versus width: 450 mm reach each side did not fit an 800 mm width | Both | RESOLVED (cross-section regenerated 2026-10-31); both sheets print 1200 mm |
| D8 | Head pan: the earlier cross-section showed a 1 DOF pan; the concept counts no head DOF and the actuator total is 10 (8 arm + 2 base) | Both | RESOLVED (cross-section regenerated 2026-10-31); owner decision: the baseline stays 10 and the head pan is excluded. The current cross-section labels the head "Fixed, No Pan DOF" |

The two sheets now agree on every printed dimension and count: width 1200 mm, height 1200 mm (overall robot envelope, not the base footprint), base 500 mm Ã 600 mm (W Ã L; the top view labels width on the left-right axis and length on the front-back axis), torso 400 mm, shoulder to shoulder 600 mm, reach 450 mm, 4 DOF per arm, 2 base DOF, 10 actuators. Review status: concept sheet `REVIEWED`, cross-section `REVIEWED` in `docs/images/ARTWORK_MANIFEST.json` (Claude audit round 7; owner confirmation pending). REVIEWED is not design approval.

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

- **Mass and cost:** the 20.59 kg 24 V economy estimate is 4.41 kg below the printed 25 kg lower target. The 26.19 kg 48 V arm-upgrade scenario falls inside the printed band but does not validate a build. The economy subtotal is ₹175,052; two 18 N·m shoulder upgrades raise it to ₹288,202 before landed costs, above the ₹2 lakh planning ceiling. See `MASS_BUDGET.md` and `COST_MODEL.md`.
- **Load screen:** the 14.64 N·m shoulder result at 1.0 kg / 450 mm and the 88.29 N·m centered-COM restoring-moment comparison are conditional static scenarios, not structural or tip-over validation. See `ACTUATOR_ANALYSIS.md` and `MECHANICAL_ANALYSIS.md`.
- **Paper recommendation:** no current branch establishes a complete feasible configuration: the 24 V economy case misses the 1 kg shoulder screen and printed mass target; the 48 V shoulder-upgrade case exceeds the planning ceiling and still lacks verified COM, battery, drive and dynamic evidence. Keep the concept unselected pending owner review.

The linked calculations are estimates only. No strength, deflection, verified stability margin, FEA, simulation, bench or physical result is claimed. Mechanical HOLD D-003 remains active.

## 12. Revision and Traceability

| Item | Value |
|---|---|
| README revision | 0.3.2 |
| Concept sheet | `docs/images/KMECH-CONCEPT-DA-04.png` |
| Cross-section sheet | `docs/images/KMECH-CROSS-SECTION-DA-04.png` |
| Manifest | `docs/images/ARTWORK_MANIFEST.json` |
| Review state | Artwork audited by Claude (round 6, 2026-10-31); owner confirmation pending. This README records what the artwork prints and does not approve any value |

## 13. Folder Contents

| File / folder | Purpose | Current status |
|---|---|---|
| `README.md` | Concept overview and study tracking | Week 4 paper disposition recorded; owner review pending |
| `REQUIREMENTS.md` | Concept requirements, assumptions and unknowns | Retain Week 1 register; update only if traceable |
| `ARCHITECTURE.md` | Configuration, dimension schedule, joints, DOF and assemblies | Updated for Week 2 |
| `MECHANICAL_ANALYSIS.md` | Load paths, workspace, stability, stiffness, serviceability | Static tip and drive scenarios documented; no structural verification |
| `ACTUATOR_ANALYSIS.md` | Every joint's torque/speed/ROM/duty/S-M-L status | Sourced paper screens documented; exact ROM/duty requirements remain unapproved |
| `INTERFACES.md` | Mechanical, compute, power, sensors, communication and cable provisions | Concept-level inventory; detailed interfaces TBD |
| `MASS_BUDGET.md` | Mass assumptions and subsystem budget | Sourced economy/nominal/high scenarios; estimates, not measured mass |
| `COST_MODEL.md` | Preliminary cost categories | Source-linked planning scenarios; not supplier quotations |
| `OPEN_QUESTIONS.md` | Decisions, unknowns, dependencies and risks | Week 4 alternatives and owner decisions recorded |
| `calculations/` | Calculation notes | `WEEK2_ARCHITECTURE_CHECKS.md`, `CALC-DA04-01_arm_drive_screen.md`; estimates only |
| `references/` | Source register | `SOURCE_REGISTER.md` |
| `reviews/` | Concept-level review record | `WEEK2_CONCEPT_REVIEW.md`; not reviewed |
| `sketches/` | Paper sketches only | `WEEK2_CONCEPT_SKETCH.svg`; not CAD |

No `cad/` directory is permitted under HOLD D-003.

## 14. Current Assessment

**Week 4 paper state: DRAFTED / NOT_REVIEWED.** The configuration, paper load/actuator screens, mass and cost scenarios are documented in the linked files. Every artwork quantity remains `CONCEPT_TARGET`; unsupported joint ranges, speed/duty requirements, interface dimensions, battery properties and centre-of-mass values remain TBD/UNKNOWN. This summary does not change task or acceptance status.

Concept-specific configuration: Humanoid upper torso with fixed head, mounted on a differential-drive chassis. Two arms each have four baseline DOF (shoulder yaw, shoulder pitch, elbow pitch and wrist pitch). The base has two driven channels: left wheel pair and right wheel pair, with four physical wheels shown. The approved study baseline is 10 actuators (8 arm + 2 base); head pan is excluded and grippers are optional/not counted. A printed future path to five-DOF arms and an advanced mobile base is not part of the baseline.

Open artwork / owner decisions: Resolve README heading/name inconsistency: its title says 'Advanced Dual-Arm', while concept name and assignment say 'Humanoid Mobile Dual-Arm'. Do not change artwork brief sections 1â12 without authorization.

The mechanical and actuator results are scenario screens. No strength, deflection, verified tip margin, gait, traction, braking, thermal-duty or physical performance has been proven; cost is an estimate, not a quotation.

## 15. Checkpoint Progress

| Week 4 deliverable | Status | Evidence |
|---|---|---|
| Architecture, dimensions and interfaces | DOCUMENTED; review pending | `ARCHITECTURE.md`, `INTERFACES.md` |
| CP2 contribution | DRAFTED; owner review pending | `feasibility/interns/INTERN-01/CP2_CONTRIBUTION.md` |
| Shoulder, drive and static tip screens | DRAFTED as assumption-based estimates; not validated | `ACTUATOR_ANALYSIS.md`, `MECHANICAL_ANALYSIS.md`, `calculations/CALC-DA04-01_arm_drive_screen.md` |
| Mass and cost scenarios | DOCUMENTED as estimates; not measured or quoted | `MASS_BUDGET.md`, `COST_MODEL.md` |
| Week 4 disposition and owner questions | DRAFTED; no design selection implied | `OPEN_QUESTIONS.md`, this README |
| Owner/reviewer acceptance | NOT RUN | Requires review against the exact PR commit |

## 16. Open Decisions

See `OPEN_QUESTIONS.md` for the full concept-specific decision and dependency register. Key unresolved items:

- **OWNER_DECISION:** Resolve README heading/name inconsistency: its title says 'Advanced Dual-Arm', while concept name and assignment say 'Humanoid Mobile Dual-Arm'. Do not change artwork brief sections 1â12 without authorization.
- **OWNER_DECISION:** Confirm whether printed future path (5-DOF arms/advanced base) must stay clearly excluded from current study baseline.
- **UNKNOWN:** Define representative arm poses/payload centres, joint ranges, speed and duty cycle.
- **UNKNOWN:** Wheel radius, track/wheelbase, wheel loading, floor friction, slope, acceleration and travel speed.
- **UNKNOWN:** Mass distribution/centre of mass and battery envelope; battery is not shown and sizing is explicitly out of scope.
- **OWNER_DECISION:** Confirm optional grippers and sensor set; cross-section camera/torso IMU vs concept camera/IMU/LiDAR space.
- **TBD:** Clarify geometry datum/pose for 1200 mm overall width, 600 mm shoulder spacing, 450 mm reach per side and 1200 mm total reach.

Exact joint ROM, coordinate frames, duty cycle, interface datums/tolerances, centre of mass and unreported geometry still require authoritative drawings or owner decisions. Cited mass, torque and cost scenarios are now documented in the linked Week 3/4 files; they remain estimates, not measured or approved design values.

## 17. HOLD D-003

Paper feasibility work only. CAD, final BOM, quotations, procurement, fabrication, assembly and physical testing remain NOT STARTED and require explicit owner decision. This template does not authorize implementation.
