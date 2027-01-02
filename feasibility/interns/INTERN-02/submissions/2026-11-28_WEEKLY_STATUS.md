# INTERN-02 submission: Weekly status, week ending 27 November

| Property | Value |
|---|---|
| Author | INTERN-02 (Divagar) |
| Source file | `Divagar_Weekly_Status.pptx`, dated 2026-11-28, in the owner's Drive |
| Source SHA-256 | `4e52e1b6d03ccac972369f219a8e3f74e7eda35ec7e5465dbcbe3e80ac237dd8` |
| Status | PROPOSED; converted automatically, not reviewed |

Paper estimates only. Nothing here is approved, verified or a quotation. Pictures are left out, and the layout may differ from the source. The text below is as submitted, so statements about D-003 reflect the date it was written.

---

KRITVA  |  MECHANICAL WORKSTREAM

INTERN-02 Weekly Status
DA-02
Humanoid Torso Dual‑Arm
DA-03
Mobile Dual‑Arm
DA-02  ·  DA-03  ·  QR-01  ·  QR-05
Repository: KritvaOS/kritva-mechanical

QR-01
Compact Quadruped
QR-05
Modular Quadruped
HOLD D-003 active  ·  Paper feasibility only  ·  Week ending 27 Nov 2026

#### Notes:
INTERN-02 weekly status for DA-02, DA-03, QR-01 and QR-05, structured after the INTERN-01 reference deck: previously completed, current status, key estimates and blockers, next activities, then supporting slides. All work is paper-only under HOLD D-003.

PREVIOUSLY COMPLETED  ·  Artwork audit (31 Oct)
Earlier: artwork audited, gaps closed

Sheets audited; D1–D4 and D6 resolved (owner decision on D6: 8 baseline actuators, 9 with head); D5 open.

DA-02

Sheets audited; D2 resolved by owner (four wheels, two drive channels); D3, D4, D5, D6 open.

DA-03

Sheets audited; D1, D2, D3, D5 resolved after cross-section regeneration; D4, D6 open.

QR-01

Sheets audited; D1–D5 resolved after regeneration; D6 (module interface, sensor module) open.

QR-05
Concept READMEs were written from the artwork, and the study was held to paper only under HOLD D-003.
2

#### Notes:
Resolved: DA-02 D1-D4 and D6; DA-03 D2; QR-01 D1, D2, D3, D5; QR-05 D1-D5. Open: DA-02 D5; DA-03 D3, D4, D5, D6; QR-01 D4, D6; QR-05 D6. REVIEWED is not design approval.

CURRENT STATUS  ·  Week ending 27 Nov
Current: drafts written for all four
Repository: KritvaOS/kritva-mechanical  ·  Status: IN PROGRESS (paper only)

Requirements registers
Architecture and interfaces
Torque and speed screens
Drafted
Drafted
Estimated

15 to 17 proposed requirements per concept; all PROPOSED
Breakdown, DOF tables and interface notes per concept
ESTIMATE: formulas and assumptions per joint; no S/M/L data

Mass budgets
Cost models
Open questions registers
Estimated
Scope only
Drafted

Estimates with bands and centre of mass; printed targets kept apart
Categories and scope listed; no cost values entered
11 questions and 5 owner decisions per concept
3

#### Notes:
Status labels: Drafted means a first paper draft exists; Estimated means calculated values tagged ESTIMATE; Scope only means the cost models list categories without values. Actuator compatibility is not assessed because no kritva-actuator data has been supplied.

KEY ESTIMATES  &  OPEN BLOCKERS
Key estimates and open blockers
| Concept | Actuators | Highest joint need (1.5×) | Est. mass | vs printed target |
| --- | --- | --- | --- | --- |
| DA-02 | 8 (+1 head) | ≈ 5.0 N·m, shoulder pitch | ≈ 10.0 kg | Inside (8–⁠12 kg) |
| DA-03 | 8 | ≈ 3.8 N·m, wheel turning | ≈ 15.7 kg | Inside (12–⁠18 kg) |
| QR-01 | 8 | ≈ 11.6 N·m, knee | ≈ 6.3 kg | Above (2.5–⁠4 kg) |
| QR-05 | 8 or 12 | ≈ 22.6 N·m, knee at 12 DOF | ≈ 10.4 kg | Above (4–⁠6 kg) |
All figures ESTIMATE. This is not a ranking or recommendation: the concepts differ in family and complexity.
Open blockers (owner / reviewer)
Controlled S/M/L actuator data (torque, speed under load, thermal, maturity) from kritva-actuator
Owner values for payload, reach or size and mass; D5 widths; battery; safety approach
Open artwork items: DA-03 D3, D4, D6; QR-01 D6; QR-05 D6 module interface
4

#### Notes:
Highest joint need is the peak torque including a 2x dynamic allowance and a 1.5x planning factor, at the output shaft (wheel torque for DA-03). Printed ranges are CONCEPT_TARGET values. No cost values are shown by request.

NEXT ACTIVITIES
What happens next

Owner decisions and actuator data
Clarify D5, set payload, reach and mass targets, battery and safety approach; supply revisioned kritva-actuator inputs.

01

Recompute joint screens
Update torque, mass and runtime when controlled inputs arrive; keep ESTIMATE tags and assumption IDs.

02

File calculations and interfaces
File CALC-DA02, DA03, QR01 and QR05; create INTERFACES.md; add kinematic, layout and cable-path sketches.

03

Registers and reviews
Add FREQ, U and RISK IDs from the registers; prepare notes for CP2–CP4 reviews.

04
5

#### Notes:
Proposed next steps, no dates committed. Owner decisions unblock actuator mapping and the requirements registers. HOLD D-003 means no CAD, BOM, quotations or procurement.

CONCEPT SET  |  FOUR CONCEPTS UNDER STUDY
Four concepts under study

PAPER ONLY

NOT TO SCALE

CONCEPT ARTWORK

DA-02   Humanoid Torso Dual-Arm
DA-03   Mobile Dual-Arm
Fixed base · 2 arms of 4 DOF
Wheeled base · 2 arms of 3 DOF
Architecture; joint mapping; torso packaging; mass budget; torque and stability estimates
Architecture; drive and battery notes; workspace and height range; wheel torque; stability
8 actuators  |  ≈ 5.0 N·m  |  ≈ 10.0 kg
8 actuators  |  ≈ 3.8 N·m  |  ≈ 15.7 kg

QR-01   Compact Quadruped
QR-05   Modular Quadruped
Four planar legs · 2 DOF each
Swappable leg modules · 8 or 12 actuators
Architecture; leg kinematics; knee and hip loads; crawl stability; mass vs printed target
Architecture; module interface; 2-DOF vs 3-DOF loads; interface mass; mass vs printed target
8 actuators  |  ≈ 11.6 N·m  |  ≈ 6.3 kg
8 or 12 actuators  |  ≈ 22.6 N·m  |  ≈ 10.4 kg
6

#### Notes:
The numbers line shows actuator count, the highest joint need with the 1.5x planning factor, and the estimated mass. All are ESTIMATES. The sheets are concept artwork, not CAD.

BREAKDOWN  |  EVIDENCE BY CONCEPT
Evidence by concept
| CONCEPT | CORE DESIGN INPUT | DOCUMENTED DETAIL | REVIEW LENS |
| --- | --- | --- | --- |
| DA-02 | Architecture + mass budget | Joint mapping; torso packaging; table-level reach | Shoulder spacing (D5) and base fixing open |
| DA-03 | Architecture + mass budget | Drive layout; battery notes; work height range | Battery, D3, D4, D5, D6 open |
| QR-01 | Architecture + mass budget | Planar leg geometry; crawl stability; hip and knee loads | Weight target and sensor baseline (D4, D6) open |
| QR-05 | Architecture + mass budget | Module interface; 2-DOF and 3-DOF loads; abduction arm | Interface definition (D6) open |

Shared baseline: architecture definition + mass budget. Concept-specific evidence is not a compatibility or fit determination.
7

#### Notes:
Each concept has the same eight drafts: README, requirements, architecture, mechanical analysis, actuator analysis, mass budget, cost model (scope only) and open questions.

DESIGN LENS  |  WHAT THE PAPER MODELS ADDRESS
What the paper models address

01

02

03

04
ARCHITECTURE
JOINT AND ACTUATOR INVENTORY
INTERFACES AND SUPPORT
MASS MODEL
Concept structure and major subsystems
Joint counts, DOF and load estimates
Packaging, cabling, stability and support cases
Mass by subsystem and centre of mass

What this stage supports
What it does not prove
A common architecture baseline for all four concepts
Traceable assumptions (A, M and S IDs) per concept
Early comparison of mass, loads and stability
Geometry is explicitly not to scale
S/M/L compatibility is not assessed
Cost values, battery and thermal behaviour remain open
8

#### Notes:
The paper models are evidence type C: calculations, comparison tables and sketches. They support structure and comparison but do not prove fit, compatibility or cost.

MERITS AND DEMERITS  |  BY CONCEPT
Merits and demerits by concept
| CONCEPT | MERITS | DEMERITS |
| --- | --- | --- |
| DA-02 | Fixed base: no wheels or battery Mass inside the printed range (≈ 10.0 kg) | Shoulder pitch ≈ 2.6 N·m is the highest load Thin tipping margin and short table reach |
| DA-03 | Mobile two-arm manipulation, stable base Wide arm overlap (≈ 400 mm) | No gripper orientation (3 DOF per arm) Turning scrub; battery unknown |
| QR-01 | Simplest legged concept, only 8 actuators Stable standing (≈ 42° tipping angle) | Mass ≈ 6.3 kg vs printed 2.5–⁠4 kg No side-step; turning needs foot slip |
| QR-05 | Swappable leg modules, 8 or 12 actuators 3-DOF modules can side-step | Interface undefined (D6) Mass ≈ 10.4 kg vs printed 4–⁠6 kg |
Drawn from the drafted analyses; all values are paper estimates and printed values are CONCEPT_TARGET.
9

#### Notes:
Fuller merits and demerits per concept are in the four-concept detailed deck. Torque and tipping figures assume payload at the worst case and flat rigid floor.

HOW THE WORK WAS DONE  |  FEASIBILITY WORKFLOW
How the work was done

STRUCTURE
Concept READMEs, architecture, DOF tables and interface notes

1

PARAMETERIZE
Assumption IDs for geometry, masses, loads and friction

2

SCREEN
Static torque with a 2× dynamic allowance and a 1.5× planning factor

3

COMPARE
Side-by-side view of mass, loads, stability and merits

4

REVIEW
Open questions and owner decisions recorded; nothing approved

5
The method is paper-only (evidence C). It does not replace CAD, testing or a validated actuator study.
10

#### Notes:
Workflow summary of what was done for each concept. The dynamic allowance and planning factor are intern assumptions, not validated margins.

INSIGHTS FROM THE ESTIMATE SCREEN  |  MASS AND LOADS
Insights from the estimate screen

#### Chart: Estimated mass vs printed target (kg)

| Category | Printed target (low) | Printed target (high) | Estimate |
|---|---|---|---|
| DA-02 | 8.0 | 12.0 | 10.0 |
| DA-03 | 12.0 | 18.0 | 15.7 |
| QR-01 | 2.5 | 4.0 | 6.3 |
| QR-05 | 4.0 | 6.0 | 10.4 |
ACTUATOR COUNT
DA-02: 8 (+1 head)
DA-03: 8 (6 arm, 2 drive)
QR-01: 8
QR-05: 8 or 12

HIGHEST JOINT NEED (1.5×)
DA-02: ≈ 5.0 N·m
DA-03: ≈ 3.8 N·m (wheel)
QR-01: ≈ 11.6 N·m
QR-05: ≈ 22.6 N·m (12 DOF)
Printed values are CONCEPT_TARGET, not requirements. QR-05 shows the 12-DOF estimate (8.5 kg at 8 DOF).
11

#### Notes:
Estimates: DA-02 about 10.0 kg, DA-03 about 15.7 kg, QR-01 about 6.3 kg (range 3.4 to 9.2), QR-05 about 10.4 kg at 12 DOF (range 5.6 to 15.2). Joint need is the output-shaft peak torque times 1.5, with 2x dynamic allowance; DA-03 value is at the wheel.

WHAT THE COMPARISON SUGGESTS  |  INSIGHTS, NOT A VERDICT
What the comparison suggests

DA-02 and DA-03 sit inside their printed mass ranges
10.0 kg vs 8–⁠12 kg and 15.7 kg vs 12–⁠18 kg. Both still have open reach and width questions (D5).

QR-01 is about 1.6–2.5× its printed weight
6.3 kg vs 2.5–⁠4 kg, with the knee at ≈ 3.9 N·m static. Mass and torque feed each other.

QR-05 depends on defining the module interface
10.4 kg at 12 DOF vs 4–⁠6 kg; the interface adds only ≈ 0.32 kg, so stiffness and the connector matter.

Wheels and legs drive different torque needs
DA-03 sizes on turning in place (≈ 2.5 N·m per channel); the legged concepts size on the knee.

Current reading is preliminary. No concept is ranked or recommended; actuator data remain open.
12

#### Notes:
Insights are observations from paper estimates. They are not a verdict on which concept to build.

WORK COMPLETED, CURRENT LIMITS AND NEXT GATES
Completed, limits and next gates

Completed / contributed
Open / not claimed
32 documents drafted: 8 per concept
Requirements, architecture, mechanical, actuator and mass drafts
Torque and mass estimates with stated assumptions
Cost models listed as scope only
Open questions and 20 owner decisions recorded
No S/M/L compatibility: source data open
No cost values, battery or thermal assessment
Artwork items D3, D4, D5 and D6 still open
Calculation files, INTERFACES.md and sketches not yet filed
Nothing approved: values are CONCEPT_TARGET or ESTIMATE
Decision gate:  resolve owner inputs  →  refresh torque and mass  →  file calculations  →  CP2–CP4 reviews.
13

#### Notes:
Closing summary: what was completed this period, what is explicitly not claimed, and the gate sequence before the next review. HOLD D-003 remains active.
