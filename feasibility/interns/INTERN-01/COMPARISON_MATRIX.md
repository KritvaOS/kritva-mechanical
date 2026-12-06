# INTERN-01 — Four-concept comparison matrix (Week 3/4 estimate)

| Property | Value |
|---|---|
| Document ID | KMECH-CMP-INTERN-01 |
| Status | PROPOSED — paper comparison; not CP4 acceptance |
| Version | 0.5.0 |
| Last Updated | 2026-12-05 |
| Assigned Intern | INTERN-01 |
| HOLD | D-003 active |

This matrix covers the four INTERN-01 concepts only. Scores are provisional and based on the linked paper estimates and calculations. EC-05 is NOT SCORED because the package does not evidence each concept's ability to demonstrate Kritva Core, Edge, Sense and Motion. This is a four-concept contribution, not the complete 12-concept study, CP4 acceptance or a recommendation.

## 1. Criteria and weights

Weights are copied from [EVALUATION_CRITERIA.md](../../EVALUATION_CRITERIA.md) and remain proposed. No weights are changed here.

| ID | Criterion | Weight |
|---|---|---:|
| EC-01 | Mechanical feasibility | 20% |
| EC-02 | Actuator availability and compatibility | 15% |
| EC-03 | Hardware cost | 20% |
| EC-04 | Fabrication simplicity | 10% |
| EC-05 | Kritva platform demonstration value | 20% |
| EC-06 | Modularity and upgrade potential | 10% |
| EC-07 | Mechanical safety | 5% |
| | **Total** | **100%** |

## 2. Provisional scorecard and minimum evidence

| Criterion | Proposed weight | DA-01 | QR-02 | DA-04 | QR-04 |
|---|---:|---:|---:|---:|---:|
| EC-01 Mechanical feasibility | 20% | 4 | 3 | 2 | 2 |
| EC-02 Actuator availability and compatibility | 15% | 4 | 2 | 3 | 2 |
| EC-03 Hardware cost | 20% | 3 | 2 | 2 | 2 |
| EC-04 Fabrication simplicity | 10% | 4 | 3 | 2 | 2 |
| EC-05 Kritva platform demonstration value | 20% | NOT SCORED | NOT SCORED | NOT SCORED | NOT SCORED |
| EC-06 Modularity and upgrade potential | 10% | 3 | 3 | 3 | 4 |
| EC-07 Mechanical safety | 5% | 3 | 2 | 2 | 2 |
| **Scored weight** | **80%** | **80%** | **80%** | **80%** | **80%** |
| **Unscored weight** | **20%** | **20%** | **20%** | **20%** | **20%** |
| **Weighted subtotal / 5 (not normalized)** | **80%** | **2.85** | **2.00** | **1.85** | **1.80** |

These are subtotals over the 80% of proposed weight that is scored; the remaining 20% is not set to zero and the subtotal is not renormalized. Confidence terms below are qualitative engineering judgments, not statistical uncertainty distributions. Each score remains provisional.

### DA-01 score basis

| Criterion | Weight | Score | Evidence and rationale | Assumptions and uncertainty |
|---|---:|---:|---|---|
| EC-01 Mechanical feasibility | 20% | 4 | Fixed tabletop, two 3-DOF arms; [architecture](../../concepts/DA-01/ARCHITECTURE.md) and [mechanical screen](../../concepts/DA-01/MECHANICAL_ANALYSIS.md). | 6.33 kg and pose/contact values are scenarios. No strength, workspace, clamp or tipping validation; medium-high uncertainty. |
| EC-02 Actuator compatibility | 15% | 4 | Conditional 4.77 Nm shoulder-pitch screen compared with the listed 10 Nm reference; [calculation](../../concepts/DA-01/calculations/CALC-DA01-01_joint_torque.md) and [actuator analysis](../../concepts/DA-01/ACTUATOR_ANALYSIS.md). | A static torque comparison does not establish speed, thermal duty, interface or availability; medium-high uncertainty. |
| EC-03 Hardware cost | 20% | 3 | Common ₹112,773 economy scenario, 56.4% of the ₹2,00,000 ceiling; [cost model](../../concepts/DA-01/COST_MODEL.md). | 6 h machining is an analyst allowance; S05 is a low-medium-confidence listing, not a quote. Freight/customs excluded; high cost uncertainty. |
| EC-04 Fabrication simplicity | 10% | 4 | Fixed base and two arms have fewer moving subsystems than the mobile or legged concepts; architecture and interface records. | Qualitative paper comparison only; dimensions, tolerance stack and manufacturing route are not verified; medium-high uncertainty. |
| EC-05 Platform demonstration value | 20% | NOT SCORED | No sourced Core/Edge/Sense/Motion capability mapping or program-owner assessment is present. See [EC-05 definition](../../EVALUATION_CRITERIA.md). | Mechanical manipulation capability is not evidence of platform integration; no score is inferred. |
| EC-06 Modularity and upgrade | 10% | 3 | Preliminary joint and arm interfaces are documented in [interfaces](../../concepts/DA-01/INTERFACES.md). | Interfaces are not dimensionally controlled or load-rated; medium-high uncertainty. |
| EC-07 Mechanical safety | 5% | 3 | Optimistic support-edge sensitivity and pinch/service risks are recorded in the [mechanical screen](../../concepts/DA-01/MECHANICAL_ANALYSIS.md) and [review register](../../concepts/DA-01/OPEN_QUESTIONS.md). | COM and support assumptions can overstate restoring moment; no hazard review or physical validation; high uncertainty. |

### QR-02 score basis

| Criterion | Weight | Score | Evidence and rationale | Assumptions and uncertainty |
|---|---:|---:|---|---|
| EC-01 Mechanical feasibility | 20% | 3 | Repeated 12-joint quadruped layout and a conservative one-leg static load screen; [architecture](../../concepts/QR-02/ARCHITECTURE.md) and [mechanical screen](../../concepts/QR-02/MECHANICAL_ANALYSIS.md). | Full robot weight on one leg is a conservative static allocation, not gait or impact; foot polygon and structure are unverified; high uncertainty. |
| EC-02 Actuator compatibility | 15% | 2 | 8.34 Nm static screen is below the 10 Nm load-only candidate but the proposed L role is 25–40 Nm; [calculation](../../concepts/QR-02/calculations/CALC-QR02-01_leg_torque.md) and [actuator analysis](../../concepts/QR-02/ACTUATOR_ANALYSIS.md). | No continuous-duty or walking validation; family-role proposal and voltage compatibility remain unqualified; high uncertainty. |
| EC-03 Hardware cost | 20% | 2 | Common ₹166,503 economy scenario, 83.3% of the ceiling; [cost model](../../concepts/QR-02/COST_MODEL.md). | Includes optional camera cost; 8 h machining allowance, 22.2/24 V conditioning, freight/customs and L-role upgrade excluded; high uncertainty. |
| EC-04 Fabrication simplicity | 10% | 3 | Repeated leg modules support common part intent; architecture and interface records. | Twelve joints, leg alignment, routing and foot interfaces have no tolerance or build trial; medium-high uncertainty. |
| EC-05 Platform demonstration value | 20% | NOT SCORED | No sourced Core/Edge/Sense/Motion capability mapping or program-owner assessment is present. See [EC-05 definition](../../EVALUATION_CRITERIA.md). | Locomotion alone is not evidence of platform integration; no score is inferred. |
| EC-06 Modularity and upgrade | 10% | 3 | Repeated module and replaceable-foot intent in [interfaces](../../concepts/QR-02/INTERFACES.md). | Mount dimensions and loads are not validated; medium-high uncertainty. |
| EC-07 Mechanical safety | 5% | 2 | One-leg static allocation and missing gait/contact validation are recorded in the [mechanical screen](../../concepts/QR-02/MECHANICAL_ANALYSIS.md) and [review register](../../concepts/QR-02/OPEN_QUESTIONS.md). | The load-share case is conservative for static support only; no dynamic stability, pinch or impact evidence; high uncertainty. |

### DA-04 score basis

| Criterion | Weight | Score | Evidence and rationale | Assumptions and uncertainty |
|---|---:|---:|---|---|
| EC-01 Mechanical feasibility | 20% | 2 | Mobile base plus two 4-DOF arms; 20.59 kg economy and 26.19 kg 18 Nm scenarios; [architecture](../../concepts/DA-04/ARCHITECTURE.md) and [mass budget](../../concepts/DA-04/MASS_BUDGET.md). | Economy mass is 4.41 kg below the printed 25 kg lower target; the in-band case uses 48 V modules. No structural or mobile stability validation; high uncertainty. |
| EC-02 Actuator compatibility | 15% | 3 | 14.64 Nm 1 kg shoulder screen exceeds the 10 Nm economy module; an 18 Nm alternative is listed but requires 48 V; [calculation](../../concepts/DA-04/calculations/CALC-DA04-01_arm_drive_screen.md) and [actuator analysis](../../concepts/DA-04/ACTUATOR_ANALYSIS.md). | Payload, link geometry and 10 rad/s² are assumptions; no duty, speed, power or interface qualification; high uncertainty. |
| EC-03 Hardware cost | 20% | 2 | Common ₹175,052 economy scenario, 87.5% of the ceiling; [cost model](../../concepts/DA-04/COST_MODEL.md). | 20 h machining allowance, imported freight/customs and 22.2/24 V conditioning excluded; 1 kg shoulder branch exceeds the ceiling; high uncertainty. |
| EC-04 Fabrication simplicity | 10% | 2 | Mobile chassis, upper structure, arms and drive integration create more interfaces than the fixed tabletop concept; architecture and mechanical records. | Qualitative estimate only; no tolerance analysis, shop review or assembly trial; high uncertainty. |
| EC-05 Platform demonstration value | 20% | NOT SCORED | No sourced Core/Edge/Sense/Motion capability mapping or program-owner assessment is present. See [EC-05 definition](../../EVALUATION_CRITERIA.md). | Mobility and manipulation do not by themselves prove platform integration; no score is inferred. |
| EC-06 Modularity and upgrade | 10% | 3 | Arm, torso and base subsystems are separately described in [interfaces](../../concepts/DA-04/INTERFACES.md). | Interfaces, power distribution and service paths are not verified; medium-high uncertainty. |
| EC-07 Mechanical safety | 5% | 2 | Static tipping sensitivity and mobile-base risks are recorded in the [mechanical screen](../../concepts/DA-04/MECHANICAL_ANALYSIS.md) and [review register](../../concepts/DA-04/OPEN_QUESTIONS.md). | Centered COM, flat ground and symmetric arms are assumptions; no braking, dynamic or hazard validation; high uncertainty. |

### QR-04 score basis

| Criterion | Weight | Score | Evidence and rationale | Assumptions and uncertainty |
|---|---:|---:|---|---|
| EC-01 Mechanical feasibility | 20% | 2 | Long-leg 12-joint layout; 7.43 kg estimate exceeds the 5–7 kg target and the upper hip-flexion screen is 11.31 Nm; [architecture](../../concepts/QR-04/ARCHITECTURE.md), [mass budget](../../concepts/QR-04/MASS_BUDGET.md), and [mechanical screen](../../concepts/QR-04/MECHANICAL_ANALYSIS.md). | Full robot weight on one leg is a conservative static screen; dimensions and contact geometry are not validated; high uncertainty. |
| EC-02 Actuator compatibility | 15% | 2 | 10 Nm candidate does not clear the 11.31 Nm high-pose screen; [calculation](../../concepts/QR-04/calculations/CALC-QR04-01_leg_torque_screen.md) and [actuator analysis](../../concepts/QR-04/ACTUATOR_ANALYSIS.md). | 7.43/7.50 kg cases, joint axes and moment arms are scenario inputs; no continuous, gait or interface qualification; high uncertainty. |
| EC-03 Hardware cost | 20% | 2 | Common ₹170,584 economy scenario, 85.3% of the ceiling; [cost model](../../concepts/QR-04/COST_MODEL.md). | Includes optional camera cost; 12 h machining allowance, freight/customs and voltage conditioning excluded; load-compatible upgrades exceed ceiling; high uncertainty. |
| EC-04 Fabrication simplicity | 10% | 2 | Twelve repeated joints and long links add alignment and mounting work; architecture and interface records. | Indicative body mount is not load-rated; no tolerance or manufacturing review; high uncertainty. |
| EC-05 Platform demonstration value | 20% | NOT SCORED | No sourced Core/Edge/Sense/Motion capability mapping or program-owner assessment is present. See [EC-05 definition](../../EVALUATION_CRITERIA.md). | Locomotion alone is not evidence of platform integration; no score is inferred. |
| EC-06 Modularity and upgrade | 10% | 4 | The concept identifies repeated leg modules and an indicative body interface in [interfaces](../../concepts/QR-04/INTERFACES.md). | The 4×M5/2×Ø5 mount remains illustrative, not load-rated or approved; medium-high uncertainty. |
| EC-07 Mechanical safety | 5% | 2 | Conservative single-leg static case and missing gait/contact validation are recorded in the [mechanical screen](../../concepts/QR-04/MECHANICAL_ANALYSIS.md) and [review register](../../concepts/QR-04/OPEN_QUESTIONS.md). | Hip-yaw offset and foot placement are not approved geometry; no dynamic stability or hazard validation; high uncertainty. |

### Minimum-evidence check

| Concept | Status | Documentary basis |
|---|---|---|
| DA-01 | PASS — documentary minimum only | Architecture/DOF, interfaces/load path, joint calculations, stability sensitivity, actuator comparison, mass/cost basis and risks are present in the linked concept records. |
| QR-02 | PASS — documentary minimum only | Architecture/DOF, interfaces/load path, joint calculations, static support screen, actuator comparison, mass/cost basis and risks are present in the linked concept records. |
| DA-04 | PASS — documentary minimum only | Architecture/DOF, interfaces/load path, joint calculations, mobile stability sensitivity, actuator comparison, mass/cost basis and risks are present in the linked concept records. |
| QR-04 | PASS — documentary minimum only | Architecture/DOF, interfaces/load path, joint calculations, static support screen, actuator comparison, mass/cost basis and risks are present in the linked concept records. |

This check means only that the minimum paper evidence categories exist for provisional scoring. It does not mean unknowns are resolved, structural or safety validation passed, a concept was accepted, or CAD is authorized.

## Evidence map

| Criterion | Per-concept references | Shared basis |
|---|---|---|
| EC-01 | [DA-01](../../concepts/DA-01/MECHANICAL_ANALYSIS.md), [QR-02](../../concepts/QR-02/MECHANICAL_ANALYSIS.md), [DA-04](../../concepts/DA-04/MECHANICAL_ANALYSIS.md), [QR-04](../../concepts/QR-04/MECHANICAL_ANALYSIS.md); mass values in the [central method](WEEK3_ESTIMATE_METHOD.md) | [Estimate method](WEEK3_ESTIMATE_METHOD.md), published artwork targets. |
| EC-02 | [DA-01](../../concepts/DA-01/ACTUATOR_ANALYSIS.md), [QR-02](../../concepts/QR-02/ACTUATOR_ANALYSIS.md), [DA-04](../../concepts/DA-04/ACTUATOR_ANALYSIS.md), [QR-04](../../concepts/QR-04/ACTUATOR_ANALYSIS.md); corresponding CALC files | [Source register](WEEK3_SOURCE_REGISTER.md), proposed family specification. |
| EC-03 | [DA-01](../../concepts/DA-01/COST_MODEL.md), [QR-02](../../concepts/QR-02/COST_MODEL.md), [DA-04](../../concepts/DA-04/COST_MODEL.md), [QR-04](../../concepts/QR-04/COST_MODEL.md) | [EVALUATION_CRITERIA.md, EC-03](../../EVALUATION_CRITERIA.md), [REQUIREMENTS_REGISTER.md, FREQ-032](../../REQUIREMENTS_REGISTER.md), [Source register](WEEK3_SOURCE_REGISTER.md). |
| EC-04 | Four concept architecture and mechanical-analysis records; see [DA-01](../../concepts/DA-01/ARCHITECTURE.md), [QR-02](../../concepts/QR-02/ARCHITECTURE.md), [DA-04](../../concepts/DA-04/ARCHITECTURE.md), [QR-04](../../concepts/QR-04/ARCHITECTURE.md) | [Estimate method](WEEK3_ESTIMATE_METHOD.md); paper-only qualitative assumptions. |
| EC-05 | NOT SCORED for all four concepts | [EVALUATION_CRITERIA.md, EC-05](../../EVALUATION_CRITERIA.md) requires Core/Edge/Sense/Motion integration evidence; this four-concept mechanical package does not provide it, and owner/program scoring is required. |
| EC-06 | [DA-01](../../concepts/DA-01/INTERFACES.md), [QR-02](../../concepts/QR-02/INTERFACES.md), [DA-04](../../concepts/DA-04/INTERFACES.md), [QR-04](../../concepts/QR-04/INTERFACES.md) | [Estimate method](WEEK3_ESTIMATE_METHOD.md); indicative interfaces are not load-rated. |
| EC-07 | [DA-01](../../concepts/DA-01/MECHANICAL_ANALYSIS.md), [QR-02](../../concepts/QR-02/MECHANICAL_ANALYSIS.md), [DA-04](../../concepts/DA-04/MECHANICAL_ANALYSIS.md), [QR-04](../../concepts/QR-04/MECHANICAL_ANALYSIS.md) | [EVALUATION_CRITERIA.md, HG-03](../../EVALUATION_CRITERIA.md); no physical safety validation. |

## 3. Weight sensitivity and rank result

The base subtotal is the sum of score × proposed weight, without dividing by the 80% scored weight. EC-05 remains unscored in every case. The alternative distributions below are sensitivity probes only; they do not amend the proposed weights or set a program priority.

| Scenario | EC-01 | EC-02 | EC-03 | EC-04 | EC-05 (unscored) | EC-06 | EC-07 | Scored weight | Subtotals DA-01 / QR-02 / DA-04 / QR-04 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Proposed baseline | 20% | 15% | 20% | 10% | 20% | 10% | 5% | 80% | 2.85 / 2.00 / 1.85 / 1.80 |
| Safety emphasis: shift 5 points EC-01 → EC-07 | 15% | 15% | 20% | 10% | 20% | 10% | 10% | 80% | 2.80 / 1.95 / 1.85 / 1.80 |
| Actuator emphasis: shift 5 points EC-04 → EC-02 | 20% | 20% | 20% | 5% | 20% | 10% | 5% | 80% | 2.85 / 1.95 / 1.90 / 1.80 |

The unresolved EC-05 score could mathematically contribute 0.00–1.00 points on the 0–5 scale at a 20% weight; this is an uncertainty envelope, not a score assigned. Under the baseline, the resulting intervals are DA-01 2.85–3.85, QR-02 2.00–3.00, DA-04 1.85–2.85 and QR-04 1.80–2.80. The scored-only subtotals order DA-01, QR-02, DA-04, QR-04 in each sensitivity scenario, but that is not an overall ranking: the possible EC-05 contribution makes adjacent total intervals overlap, including for QR-02 and DA-04. **No complete ranking or shortlist is reported.** Only four of twelve concepts are covered, and owner/program review remains outstanding.

## 4. Common cost basis and independent hard gates (INR)

The ₹2,00,000 study ceiling is from [EVALUATION_CRITERIA.md, EC-03](../../EVALUATION_CRITERIA.md) and FREQ-032; it is not a procurement budget. EC-03 and HG-01 use the same economy scenario for all four concepts. Load/role upgrades remain separate under HG-02 and do not replace the baseline cost in the gate comparison. These are estimates, not quotes. Freight/customs and some voltage conditioning are excluded.

| Concept | Economy scenario | Ceiling used | Headroom | EC-03 score | Basis and limitation |
|---|---:|---:|---:|---:|---|
| DA-01 | ₹112,773 | 56.4% | ₹87,227 | 3 | Camera cost included. S05 AK80-8 is a low-medium-confidence listing sensitivity, not a quote; this alternative costs ₹746,480 before tax/delivery. |
| QR-02 | ₹166,503 | 83.3% | ₹33,497 | 2 | Includes optional camera cost. 10 Nm economy case is not the proposed L role; load/role alternatives are separate. |
| DA-04 | ₹175,052 | 87.5% | ₹24,948 | 2 | Includes camera/grippers and two motor/driver listings; the 1 kg shoulder upgrade is ₹288,202 and uses 48 V. |
| QR-04 | ₹170,584 | 85.3% | ₹29,416 | 2 | Includes optional camera cost; the four-axis load-only upgrade is ₹396,885. |

The cost scores are provisional qualitative applications of the 0–5 scale, not thresholds defined by EC-03. DA-01 uses materially less of the ceiling; the other three use 83–88% before exclusions. Each cost model uses the S10 ₹600/hour CNC guide rate as a medium-low-confidence planning assumption with analyst-estimated hours, not a supplier quote. S06 T25-40 figures are low-confidence third-party Flowntro profiles that explicitly say HEBI has not confirmed the data; they are stress cases, not verified offers. S05 and S10 caveats are repeated in the cost models where their values feed totals.

An 18% import-tax-only sensitivity is itemized in each cost model for Makiina modules; it is not a landed-cost estimate. QR-02/QR-04 camera price is included in the scenario subtotal but sensor mass is kept as a separate branch.

## 5. Independent hard gates

| Gate | DA-01 | QR-02 | DA-04 | QR-04 |
|---|---|---|---|---|
| HG-01 Cost against ₹2 lakh | PASS — economy estimate only; 56.4% of ceiling | PASS — economy estimate only; 83.3% of ceiling | PASS — economy estimate only; 87.5% of ceiling | PASS — economy estimate only; 85.3% of ceiling |
| HG-02 Actuator compatibility | CONDITIONAL — paper torque pass; no selected variant | NOT PASSED — L role and load-only economy do not align | NOT PASSED — 1 kg case requires a voltage/price change | NOT PASSED — high hip-flexion load exceeds economy candidate |
| HG-03 Mechanical safety | NOT PASSED — tipping/fixture verification absent | NOT PASSED — gait/contact/stability verification absent | NOT PASSED — tall mobile stability/hazard validation absent | NOT PASSED — long-leg gait/mount validation absent |
| HG-04 D-003 respected | PASS — no build or procurement | PASS — no build or procurement | PASS — no build or procurement | PASS — no build or procurement |

A hard-gate outcome is separate from the weighted subtotal. HG-01 passes only for the stated economy cost estimate; it does not establish actuator compatibility, landed cost, readiness or permission to implement. No concept is represented as ready for implementation. No final recommendation is made before CP4, owner decisions and the remaining eight concept assessments.