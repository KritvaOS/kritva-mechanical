# INTERN-01 submission: Engineering update and calculations

| Property | Value |
|---|---|
| Author | INTERN-01 (Amardeep) |
| Source file | `Amar_Engineering_Update_and_Calculations.md`, dated 2026-12-13, in the owner's Drive |
| Source SHA-256 | `f478268808e9a379c3cf23475fca02067a50995268759378e91dc8cdbc557081` |
| Status | PROPOSED; converted automatically, not reviewed |

Paper estimates only. Nothing here is approved, verified or a quotation. The layout may differ from the source. The text below is as submitted, so statements about D-003 reflect the date it was written.

---

## Amar / INTERN-01 — Engineering Update and BOM Cost Tracker

**Prepared:** 2026-12-13
**Concepts:** DA-01, QR-02, DA-04, QR-04
**Evidence class:** C — paper calculations and estimate sensitivity only
**Status:** PROPOSED / ESTIMATE. Not a design release, CAD revision, final BOM, supplier quotation, safety case, or procurement approval.

### 1. Scope and governance boundary

The current repository state still records programme decision D-003 as **HOLD** for robot-level CAD, CAD-derived mass properties, structural simulation/FEA, component selection, final BOMs, supplier quotations, procurement, fabrication, prototypes and design freeze. D-052 only lifted the hold for actuator workstreams; D-202 confirms that D-003 remains active for robot-level mechanical activity.

Accordingly, this update does **not** create or modify robot CAD geometry, drawings, assemblies, selected materials, selected actuators, supplier quotations or a released BOM. The previous STEP/STL concept drafts are not upgraded or represented as design-approved. This package strengthens the paper engineering screens and provides an editable, estimate-only BOM/price tracker.

A formal programme owner decision must identify the robot architecture and exact scope released from D-003 before the CAD designs can be completed. The repository's `docs/CAD_WORKFLOW.md` requires this decision to be recorded in `kritva-program`; a chat confirmation alone does not alter the recorded gate.

### 2. Executive engineering findings

| Concept | Existing nominal mass estimate | Concept mass target | New sensitivity finding | Main concern |
|---|---:|---:|---|---|
| DA-01 | 6.33 kg | 5–8 kg | Two fully extended arms give about 4.99 N·m combined gravity pitch moment against an optimistic 7.76 N·m centered-base restoring moment. | Stability is sensitive to real arm/base COM and the unresolved conditional shoulder-pitch axis. |
| QR-02 | 6.30 kg | 4–6 kg | At +1 kg payload, the one-leg full-weight screen is 9.67 N·m at 1.5× and 12.89 N·m at 2.0×. | Nominal mass already exceeds the target upper bound by 0.30 kg; proposed L-class continuous role is not met by the 10 N·m price anchor. |
| DA-04 | 20.59 kg 24 V economy / 26.19 kg 48 V higher-torque alternative | 25–35 kg | With rolling resistance and 75% drivetrain efficiency, the 35 kg / 5° / 0.5 m·s⁻² drive sensitivity is 3.23 N·m per driven side at 1.5×. | The 24 V economy shoulder case misses the 1 kg payload torque screen; the higher-torque actuator branch is 48 V and changes the power architecture. |
| QR-04 | 7.43 kg | 5–7 kg | At +1 kg payload, the single-leg hip-flexion screen is 12.83 N·m at 1.5× and 17.10 N·m at 2.0×. | Nominal mass exceeds target by 0.43 kg; the 10 N·m comparison actuator misses the upper pose screen. |

All figures above are calculations from explicit assumptions. They are not validated dynamic loads, actuator continuous ratings or evidence of safe operation.

### 3. Updated torque and payload sensitivity

#### Method

For the arm calculations, the source point-mass gravity torque and inertia are retained from the repository's calculation notes:

- Gravity torque: `τ_g = Σ(m_i · g · r_i)`
- Inertia: `I = Σ(m_i · r_i²)`
- Inertial torque: `τ_i = I · α`
- Planning screen: `τ_screen = (τ_g + τ_i) · DAF`

For the quadrupeds, the single-leg load-sharing screen is:

`τ_screen = (m_robot + m_payload) · g · d_perp · DAF`

where `d_perp` is a scenario moment arm. The full robot weight is assigned to one representative leg; this is deliberately conservative for a static load-sharing screen but is not a gait or impact model.

#### Results

| Concept / joint case | Static gravity input | Inertia | Assumed α | DAF | Torque screen |
|---|---:|---:|---:|---:|---:|
| DA-01 shoulder pitch, conditional branch | 2.494 N·m | 0.06834 kg·m² | 10 rad/s² | 1.5× | **4.766 N·m** |
| DA-01 shoulder yaw, vertical-axis idealisation | 0 N·m | 0.06834 kg·m² | 10 rad/s² | 1.5× | **1.025 N·m** |
| DA-01 elbow pitch | 0.780 N·m | 0.01091 kg·m² | 10 rad/s² | 1.5× | **1.334 N·m** |
| DA-01 wrist pitch alternative | 0.190 N·m | 0.00132 kg·m² | 10 rad/s² | 1.5× | **0.305 N·m** |
| DA-04 shoulder pitch, 0.5 kg payload | 4.70 N·m | 0.18432 kg·m² | 10 rad/s² | 1.5× | **9.815 N·m** |
| DA-04 shoulder pitch, 1.0 kg payload | 6.90 N·m | 0.28557 kg·m² | 10 rad/s² | 1.5× | **14.634 N·m** |
| DA-04 elbow pitch, 1.0 kg payload | 2.93 N·m | 0.06206 kg·m² | 10 rad/s² | 1.5× | **5.326 N·m** |
| DA-04 wrist pitch, 1.0 kg payload | 0.79 N·m | 0.00586 kg·m² | 10 rad/s² | 1.5× | **1.273 N·m** |
| QR-02 hip flexion, 6.30 kg robot, no payload | 5.562 N·m | — | — | 1.5× | **8.343 N·m** |
| QR-02 hip flexion, +1.0 kg payload | 6.445 N·m | — | — | 1.5× / 2.0× | **9.668 / 12.890 N·m** |
| QR-04 hip flexion, 7.43 kg robot, no payload | 7.537 N·m | — | — | 1.5× | **11.305 N·m** |
| QR-04 hip flexion, +1.0 kg payload | 8.551 N·m | — | — | 1.5× / 2.0× | **12.827 / 17.102 N·m** |

**Interpretation:** A 1.5× or 2.0× value is only a sensitivity multiplier. It is not a certified safety factor. The calculations still omit actuator thermal duty, gearbox efficiency, friction, cable loads, distributed link inertia, impact, ground reaction transients, torque-speed curves and control limits. DA-01's pitch axis and wrist-axis alternatives remain conditional and must not be silently added to its six-actuator baseline.

### 4. Drive and stability sensitivities

#### DA-04 differential drive

Updated per-side torque model:

`τ_side = m · [g·sin(θ) + a + Crr·g·cos(θ)] · r / (2·η) · DAF`

Editable workbook assumptions: 5° grade, 0.5 m/s² acceleration, rolling-resistance coefficient `Crr = 0.05`, 50 mm wheel radius, 75% drivetrain efficiency and 1.5× headroom.

| Robot mass | Torque per driven side with DAF | Speed at 25 rpm and 50 mm wheel radius |
|---:|---:|---:|
| 25 kg | 2.30 N·m | 0.131 m/s |
| 30 kg | 2.77 N·m | 0.131 m/s |
| 35 kg | 3.23 N·m | 0.131 m/s |

The earlier 1.27–1.78 N·m screen did not include rolling resistance and drivetrain efficiency loss. The revised values are a more conservative scenario, not a verified motor requirement. The 25 rpm value is retained because the source listing's title and description conflict (25 versus 35 rpm); it does not demonstrate that 0.131 m/s is an acceptable operating speed.

#### Static tip-moment sensitivity

- **DA-01:** `6.33 kg · 9.81 m/s² · 0.125 m = 7.76 N·m` optimistic restoring moment, assuming total mass acts at the centre of a 250 mm-deep base. Two arms each at the source static shoulder gravity moment of about 2.494 N·m give a combined 4.99 N·m. That is about 64% of the optimistic restoring moment before acceleration or COM movement. It is not a tip-over pass; actual restoring moment may be materially lower.
- **DA-04:** For a 30 kg robot and 600 mm wheelbase, idealized restoring moment is 88.29 N·m with COM centred, 73.58 N·m with a 50 mm forward offset and 58.86 N·m with a 100 mm offset. Compared with the two-arm static shoulder moment of 13.8 N·m, the ratios are about 15.6%, 18.8% and 23.5%. Arm mass and arm-induced movement of total COM are not included, so these are only trend indicators.

### 5. Conditional structural section screens

A simple beam calculation was added for representative members. The workbook calculates section properties for square hollow sections:

- 20×20×2 mm: area 144 mm², `I = 7,872 mm⁴`, `Z = 787.2 mm³`.
- 40×40×3 mm: area 444 mm², `I = 101,972 mm⁴`, `Z = 5,098.6 mm³`.

A 6082-T6 datasheet reference is used only for illustrative elastic properties (`E = 70 GPa`) and typical proof stress (`310 MPa`). Actual alloy, temper, product form, wall thickness, certification and design allowable have not been selected or verified. Stress ratios are not safety factors.

| Case | Idealised model | DAF | Bending stress | Elastic deflection |
|---|---|---:|---:|---:|
| DA-01 distal forearm | 0.56 kg point mass at 175 mm cantilever tip, 20×20×2 | 1.5× | 1.83 MPa | 0.0267 mm |
| DA-04 distal forearm | 1.387 kg point mass at 225 mm cantilever tip, 20×20×2 | 1.5× | 5.83 MPa | 0.1406 mm |
| QR-02 representative joint moment | 9.6678 N·m input, 20×20×2 section modulus proxy | 1.0× (torque input already includes headroom) | 12.28 MPa | Not calculated |
| QR-04 representative joint moment | 12.8265 N·m input, 20×20×2 section modulus proxy | 1.0× (torque input already includes headroom) | 16.29 MPa | Not calculated |
| DA-04 chassis rail | 30 kg uniformly distributed over two 600 mm, 40×40×3 rails, simply supported | 2.0× | 4.33 MPa | 0.116 mm |

These numbers must not be read as structural passes. They omit local buckling, weak-axis effects, torsion, cut-outs, bolt and bearing loads, joints, welds, contact stresses, fatigue, vibration, impact, corrosion, tolerance stack-up, and load sharing through real assemblies. In the quadruped rows the joint torque is mapped to a tube section modulus only as a rough bending proxy; the real bracket/link load path must be defined first.

### 6. Material takeoff arithmetic (not material selection)

The material estimator uses 2,700 kg/m³ density for geometry-based mass arithmetic. It contains the following partial takeoffs from existing paper geometry assumptions:

| Concept | Element | Estimated mass |
|---|---|---:|
| DA-01 | 300×250×4 mm base plate | 0.810 kg |
| DA-01 | 700 mm total 20×20×2 tube | 0.272 kg |
| QR-02 | Two 350×260×1.5 mm panels | 0.737 kg |
| QR-02 | 880 mm total 20×20×2 tube | 0.342 kg |
| DA-04 | 500×600×4 mm base plate | 3.240 kg |
| DA-04 | 3,400 mm total 40×40×3 rails | 4.076 kg |
| DA-04 | Two 400×600×1.5 mm torso panels | 1.944 kg |
| DA-04 | 900 mm total 20×20×2 arm tube | 0.350 kg |
| QR-04 | Two 450×280×2 mm body panels | 1.361 kg |
| QR-04 | 1,120 mm total 20×20×2 tube | 0.435 kg |

The workbook applies the ₹430/kg historical proxy only to flat stock. Tube/extrusion pricing is intentionally blank because the existing source is a flat-stock price proxy and should not be transferred to a different product form. These takeoffs cover only the listed plates/tubes and are not complete mass budgets.

### 7. Cost tracking workbook

The Excel workbook includes:

1. **Overview:** concept mass ranges, historical cost subtotal and percentage of the ₹2,00,000 comparison ceiling.
2. **BOM Tracker:** editable category-level cost tracker for the four concepts. It carries the previous reference prices as starting assumptions, leaves supplier/quote fields blank, and calculates extended ex-tax and landed estimates.
3. **Material Estimator:** formula-driven plate and square-tube mass arithmetic; tube price remains blank.
4. **Torque Sensitivity:** editable scenario inputs and calculated gravity, inertial and headroom torque.
5. **Structural Screens:** section properties, beam stress and deflection formulas.
6. **Drive & Stability:** rolling-resistance/efficiency drive torque and COM-shift sensitivity.
7. **Historical Cost Baseline:** line-level reconstruction of the prior cost-model snapshots.
8. **Inputs & Sources:** repository policy, source links, assumptions and maturity boundaries.

#### Historical estimate subtotals reconstructed

| Concept | Historical estimate subtotal | Share of ₹2,00,000 study ceiling |
|---|---:|---:|
| DA-01 | ₹112,773 | 56.4% |
| QR-02 | ₹166,503 | 83.3% |
| DA-04 | ₹175,051 | 87.5% |
| QR-04 | ₹170,584 | 85.3% |

These are reconstructed from the repository's Week 3/4 cost lines, not refreshed prices. The DA-04 workbook sum is ₹175,051 from unrounded inputs; the repository's displayed rounded line-item subtotal is ₹175,052 (₹1 rounding difference). The source snapshot is 2026-11-28 and the estimate report was revised 2026-12-05. USD/INR conversion uses the historical 27-Nov-2026 rate ₹92.9139/USD. Foreign shipping/customs are not included; an 18% tax-only sensitivity is not a customs calculation. Certain totals include optional camera branches. The ₹2,00,000 number is a comparison ceiling, not an approved procurement budget.

The DA-04 24 V economy case does not meet the 1.0 kg payload shoulder-pitch screen. Its 18 N·m alternative raises the earlier estimate to ₹288,202 before landing costs and uses 48 V, so it creates a voltage-architecture issue. QR-02 and QR-04 low-price actuator cases do not demonstrate compliance with the proposed L-family continuous torque band. A cost-under-ceiling figure alone is not a feasibility pass.

### 8. Decisions and evidence required before detailed CAD

1. Record a programme decision that explicitly releases robot-level CAD, identifying the concept(s), activities and restrictions being lifted. D-003 must not be inferred as released from the previous chat statement.
2. Confirm per-concept frame origins, axes, joint axes, zero positions, positive direction and ranges. The common convention is X forward, Y left, Z up, but each concept must record its frame and every joint axis.
3. Resolve dimensional conflicts in the artwork/targets. In particular, DA-01 overall width, base width and lateral arm reach need one consistent definition; DA-04 overall width, shoulder spacing and arm reach need a defined pose and datum.
4. Define operational payload, arm pose, walking gait, speed, acceleration, slope, duty cycle, environment and service life.
5. Obtain actuator continuous/peak torque-speed curves, thermal ratings, gearbox efficiency, inertia, backlash, mounting interfaces, voltage and controller limits. Do not use a price anchor as an actuator qualification.
6. Define actual link sections, plate thicknesses, bearing arrangements, fastener grades, joint housings, wheel/foot interfaces, tolerances and manufacturable assembly details.
7. Recompute full assembly COM, tip/traction/braking, leg ground-reaction and dynamic loads with accepted geometry and operating cases.
8. Complete detailed structural checks (including bolts, bearing seats, welds, fatigue, local buckling, deflection limits and dynamic response) and independent review.
9. Only after the gate permits it, complete the uniquely identified BOM, source current dated supplier quotations, taxes, shipping/customs, lead times and availability; then reconcile against budget.

### 9. Source register

Primary repository sources:
- [CAD workflow and implementation gate](https://github.com/KritvaOS/kritva-mechanical/blob/main/docs/CAD_WORKFLOW.md)
- [Intern assignments and D-003 boundary](https://github.com/KritvaOS/kritva-mechanical/blob/main/feasibility/INTERN_ASSIGNMENTS.md)
- [Mechanical design guidelines](https://github.com/KritvaOS/kritva-mechanical/blob/main/feasibility/DESIGN_GUIDELINES.md)
- [INTERN-01 estimate method](https://github.com/KritvaOS/kritva-mechanical/blob/main/feasibility/interns/INTERN-01/WEEK3_ESTIMATE_METHOD.md)
- [INTERN-01 source register](https://github.com/KritvaOS/kritva-mechanical/blob/main/feasibility/interns/INTERN-01/WEEK3_SOURCE_REGISTER.md)
- [Programme decision log](https://github.com/KritvaOS/kritva-program/blob/main/v2/DECISIONS.md)
- [6082 aluminium datasheet](https://d2zo35mdb530wx.cloudfront.net/_legacy/UCPthyssenkruppBAMXUK/assets.files/material-data-sheets/aluminium/6082.pdf)

**Conclusion:** The calculations and the pricing workbook are materially more useful for a design review and estimate update, but the evidence remains paper-only. Robot CAD completion and a released BOM must wait for the formal programme gate to be changed.
