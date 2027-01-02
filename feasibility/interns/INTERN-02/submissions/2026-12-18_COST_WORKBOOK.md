# INTERN-02 submission: Feasibility and cost workbook (values only; formulas are not kept)

| Property | Value |
|---|---|
| Author | INTERN-02 (Divagar) |
| Source file | `Divagar_cost.xlsx`, dated 2026-12-18, in the owner's Drive |
| Source SHA-256 | `f8ea4fe215784a7db1154d96f101f56debf8a0bb2f6848e10a60d1ea2c714dca` |
| Status | PROPOSED; converted automatically, not reviewed |

Paper estimates only. Nothing here is approved, verified or a quotation. Pictures are left out, and the layout may differ from the source. The text below is as submitted, so statements about D-003 reflect the date it was written.

---

### Overview

INTERN-02 — Engineering Feasibility & BOM Cost Workbook

Paper-based cost screens and editable cost tracker for QR-01, DA-02, DA-03 and QR-05. D-003 HOLD remains active: not a released CAD package, BOM, supplier quotation, procurement approval, or safety validation.

| Concept | Architecture | Baseline actuated DOF / drive | Estimated mass kg (nominal) | Concept mass target kg | Planning subtotal INR (reference prices) | % of ₹200k study ceiling | Main engineering issue from current paper evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| QR-01 | Four legs, 2 DOF each | 8 | — / 6.3 / — | See concept sheet (CONCEPT_TARGET) | 133428 | 0.667 | Estimated mass sits above its printed target; knee screen of about 11.5 N·m is above the 10 Nm anchor price used here. |
| DA-02 | Fixed base, 2 arms of 4 DOF | 8 (2 arms × 4 DOF) | — / 10.0 / — | See concept sheet (CONCEPT_TARGET) | 131101 | 0.656 | Printed 800 mm width is not reconciled with the reach figures; highest arm joint screen is about 5.0 N·m, within the 10 Nm anchor. |
| DA-03 | Wheeled base, 2 arms of 3 DOF | 8 (2 arms × 3 DOF + wheel drive; split to confirm) | — / 15.7 / — | See concept sheet (CONCEPT_TARGET) | 169117 | 0.846 | Reach 350 mm, width 800 mm and total reach 800 mm cannot all hold; the drive line may double count wheel actuators. Highest joint screen about 5.3 N·m. |
| QR-05 | Swappable leg modules | 8 (12 in the 3-DOF variant) | — / 10.4 / — | See concept sheet (CONCEPT_TARGET) | 137801 | 0.689 | Estimated mass above its printed target; about 22.6 N·m knee screen is far above the 10 Nm anchor; module interface is undefined. |
| QR-05 12-act | Swappable leg modules, 12-actuator variant | 12 | — / 10.4 / — | See concept sheet (CONCEPT_TARGET) | 171250 | 0.856 | Adds four actuators at the same 10 Nm anchor price; extra controller, bearing and harness cost is not priced. |

Important: reference prices are carried from the INTERN-01 snapshot (2026-11-28) and are not refreshed, not quotes, and exclude shipping, customs and voltage-conditioning costs. Only one actuator price anchor exists (10 Nm class); QR-01 and QR-05 need more torque, so their actuator cost is probably understated. Optional camera lines are included in the QR-01, DA-02, DA-03 and QR-05 subtotals, and material is the geometry takeoff priced at the plate proxy. ₹2,00,000 is a comparison ceiling, not approved spend. Tracker lines marked TBD are not zero cost.

| Workbook sheet | Purpose | Maturity boundary |
| --- | --- | --- |
| BOM Tracker | Category-level cost-input tracker | Not a released or approved BOM |
| Material Estimator | Plate and tube geometry takeoff per concept | Dimensions are analyst inputs, not drawings |
| Torque Sensitivity | Joint torque scenarios with DAF sensitivities | Not continuous torque or actuator qualification |
| Structural Screens | Idealised beam checks for arms, shanks and DA-03 rails | Not a structural pass |
| Drive & Stability | DA-03 wheel torque, scrub, tip moment; quadruped foot loads | Sensitivity only, not performance validation |
| Historical Cost Baseline | Repository Week-3 price snapshot, applied to these concepts | Not current price or quote |
| Inputs & Sources | Assumptions, source dates and gate rules | Review source URLs before use |

Actuator price sensitivity — public retail listings seen 2026-12-18 (not quotes, not selections)

| Concept | Stand-in actuator (torque matched on peak) | Listing price USD | Subtotal INR with stand-in | % of INR 2,00,000 ceiling | Note |
| --- | --- | --- | --- | --- | --- |
| QR-01 | RobStride RS00 (14 N·m peak, 5 N·m rated) | 185 | 204042 | 1.02 | Peak covers the 11.5 N·m knee screen; rated torque does not. Listings seen from about $125 to $185. |
| QR-05 | RobStride RS03 (60 N·m peak) | 224 | 237405 | 1.187 | Needed for the 22.6 N·m knee screen; RS00 is too small. Listing shown as a from-price. |
| DA-02 | RobStride EduLite05 (6 N·m peak, 1.8 N·m rated) | 80 | 123668 | 0.618 | Peak covers the 5.0 N·m shoulder screen; rated torque does not. Listings seen from $70 to $99. |
| DA-03 | RobStride EduLite05 (6 N·m peak, 1.8 N·m rated) | 80 | 161683 | 0.808 | Peak covers the 5.3 N·m yaw screen; rated torque does not. |

### Historical Cost Baseline

Cost Baseline — Reference Only

Reference prices carried from the INTERN-01 Week 3/4 snapshot (source price snapshot 2026-11-28, FX USD/INR 92.9139) and applied to the QR-01, DA-02, DA-03 and QR-05 paper scopes. Not current vendor quotes, not landed totals, not procurement authorization.

| Concept | Category | Description | Quantity | Unit | Unit price | Currency | FX to INR | Tax % | Input maturity | Source ID | Notes | Extended INR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| QR-01 | Actuation | Makiina medium integrated actuator — comparison anchor, not selection | 8 | ea | 90 | USD | 92.914 | 0 | Manufacturer list snapshot; excludes landing costs | S02 | Knee screen torque about 11.5 N·m exceeds the 10 Nm anchor, so the real actuator price is likely higher. Anchor only. | 66898 |
| QR-01 | Energy storage | 8 Ah battery scenario, pro-rated from 10 Ah listing | 0.8 | 10Ah-equivalent | 6899 | INR | 1 | 0 | Analyst pro-rata estimate, not catalog SKU | S11 | 22.2 V nominal; BMS and voltage compatibility require design. | 5519.2 |
| QR-01 | Energy storage | 6S 20 A BMS listing | 1 | ea | 629 | INR | 1 | 0 | Seller listing snapshot | S12 | 20 A rating not validated for robot current. | 629 |
| QR-01 | Compute | Raspberry Pi 5 4 GB board-only MSRP reference | 1 | ea | 110 | USD | 92.914 | 0 | Manufacturer MSRP conversion; excludes kit/import | S15/S16 | Not a complete compute assembly. | 10220.5 |
| QR-01 | Vision | OAK-D Lite camera listing — optional cost branch | 1 | ea | 36799 | INR | 1 | 0 | Seller list snapshot; page reports GST included | S14 | Optional camera price included, as in the INTERN-01 quadruped cases. Confirm with owner. | 36799 |
| QR-01 | Material | Aluminium structure stock — plate and tube from the Material Estimator takeoff | 2.47 | kg | 430 | INR | 1 | 0 | Market proxy; not exact grade/shape/quote | S09 | Mass from the Material Estimator geometry takeoff (plate + tube) priced at the 6061 plate proxy of INR 430/kg. Tube price is a stand-in; allowances for offcuts are not included. | 1062.1 |
| QR-01 | Manufacturing allowance | CNC time planning allowance | 8 | h | 600 | INR | 1 | 0 | Analyst hours × medium-low guide rate | S10 | Analyst hours set by analogy to INTERN-01 quadruped (8 h); not a supplier quote. | 4800 |
| QR-01 | Manufacturing allowance | Fabrication/setup allowance | 1 | lot | 3000 | INR | 1 | 0 | Analyst allowance | Estimate | No shop quote. | 3000 |
| QR-01 | Integration allowance | Harness and safety allowance | 1 | lot | 4500 | INR | 1 | 0 | Analyst allowance | Estimate | Not electrical design BOM. | 4500 |
| DA-02 | Actuation | Makiina medium integrated actuator — comparison anchor, not selection | 8 | ea | 90 | USD | 92.914 | 0 | Manufacturer list snapshot; excludes landing costs | S02 | Highest screen torque about 5.0 N·m (shoulder pitch) is within the 10 Nm anchor. | 66898 |
| DA-02 | Compute | Raspberry Pi 5 4 GB board-only MSRP reference | 1 | ea | 110 | USD | 92.914 | 0 | Manufacturer MSRP conversion; excludes kit/import | S15/S16 | Not a complete compute assembly. | 10220.5 |
| DA-02 | Vision | OAK-D Lite camera listing | 1 | ea | 36799 | INR | 1 | 0 | Seller list snapshot; page reports GST included | S14 | Camera/mast scope; optional if owner removes camera. | 36799 |
| DA-02 | Power | 24 V, 10 A, 240 W SMPS listing | 1 | ea | 1732 | INR | 1 | 0 | Seller listing snapshot | S17 | No validated system power design. | 1732 |
| DA-02 | End effector | Light gripper kit | 2 | ea | 489 | INR | 1 | 0 | Seller listing snapshot | S19 | Grip force is not specified. | 978 |
| DA-02 | End effector | MG995 servo for light gripper | 2 | ea | 304.27 | INR | 1 | 0 | Seller listing snapshot; price includes GST | S20 | Hobby/demo servo; not force-qualified. | 608.54 |
| DA-02 | Material | Aluminium structure stock — plate and tube from the Material Estimator takeoff | 3.64 | kg | 430 | INR | 1 | 0 | Market proxy; not exact grade/shape/quote | S09 | Mass from the Material Estimator geometry takeoff (plate + tube) priced at the 6061 plate proxy of INR 430/kg. Tube price is a stand-in; allowances for offcuts are not included. | 1565.2 |
| DA-02 | Manufacturing allowance | CNC time planning allowance | 8 | h | 600 | INR | 1 | 0 | Analyst hours × medium-low guide rate | S10 | Analyst hours set by analogy to INTERN-01 fixed dual arm (6 h); not a supplier quote. | 4800 |
| DA-02 | Manufacturing allowance | Fabrication/setup allowance | 1 | lot | 3000 | INR | 1 | 0 | Analyst allowance | Estimate | No shop quote. | 3000 |
| DA-02 | Integration allowance | Harness and safety allowance | 1 | lot | 4500 | INR | 1 | 0 | Analyst allowance | Estimate | Not electrical design BOM. | 4500 |
| DA-03 | Actuation | Makiina medium integrated actuator — comparison anchor, not selection | 8 | ea | 90 | USD | 92.914 | 0 | Manufacturer list snapshot; excludes landing costs | S02 | Highest screen torque about 5.3 N·m (yaw module under transit shock) is within the 10 Nm anchor. | 66898 |
| DA-03 | Drive | 24 V 100 W motor + dual-driver listing | 2 | ea | 11664 | INR | 1 | 0.18 | Seller listing ex-GST plus 18% tax sensitivity | S18 | Counted conservatively as in INTERN-01 mobile case. May double count if wheel drive is already among the 8 actuators. | 27527 |
| DA-03 | Energy storage | 22.2 V 10 Ah pack listing | 1 | ea | 6899 | INR | 1 | 0 | Seller listing snapshot | S11 | No BMS included; direct 24 V compatibility not assumed. | 6899 |
| DA-03 | Energy storage | 6S 20 A BMS listing | 1 | ea | 629 | INR | 1 | 0 | Seller listing snapshot | S12 | 20 A rating not validated for robot current. | 629 |
| DA-03 | Compute | Raspberry Pi 5 4 GB board-only MSRP reference | 1 | ea | 110 | USD | 92.914 | 0 | Manufacturer MSRP conversion; excludes kit/import | S15/S16 | Not a complete compute assembly. | 10220.5 |
| DA-03 | Vision | OAK-D Lite camera listing | 1 | ea | 36799 | INR | 1 | 0 | Seller list snapshot; page reports GST included | S14 | Camera/mast scope. | 36799 |
| DA-03 | End effector | Light gripper kit | 2 | ea | 489 | INR | 1 | 0 | Seller listing snapshot | S19 | Grip force is not specified. | 978 |
| DA-03 | End effector | MG995 servo for light gripper | 2 | ea | 304.27 | INR | 1 | 0 | Seller listing snapshot; price includes GST | S20 | Hobby/demo servo; not force-qualified. | 608.54 |
| DA-03 | Material | Aluminium structure stock — plate and tube from the Material Estimator takeoff | 6.18 | kg | 430 | INR | 1 | 0 | Market proxy; not exact grade/shape/quote | S09 | Mass from the Material Estimator geometry takeoff (plate + tube) priced at the 6061 plate proxy of INR 430/kg. Tube price is a stand-in; allowances for offcuts are not included. | 2657.4 |
| DA-03 | Manufacturing allowance | CNC time planning allowance | 14 | h | 600 | INR | 1 | 0 | Analyst hours × medium-low guide rate | S10 | Analyst hours set by analogy to INTERN-01 mobile dual arm (20 h) scaled by mass; not a supplier quote. | 8400 |
| DA-03 | Manufacturing allowance | Fabrication/setup allowance | 1 | lot | 3000 | INR | 1 | 0 | Analyst allowance | Estimate | No shop quote. | 3000 |
| DA-03 | Integration allowance | Harness and safety allowance | 1 | lot | 4500 | INR | 1 | 0 | Analyst allowance | Estimate | Not electrical design BOM. | 4500 |
| QR-05 | Actuation | Makiina medium integrated actuator — comparison anchor, not selection | 8 | ea | 90 | USD | 92.914 | 0 | Manufacturer list snapshot; excludes landing costs | S02 | Knee screen torque about 22.6 N·m (12-DOF) is well above the 10 Nm anchor, so the real actuator price is likely much higher. Anchor only. | 66898 |
| QR-05 | Energy storage | 22.2 V 10 Ah pack listing | 1 | ea | 6899 | INR | 1 | 0 | Seller listing snapshot | S11 | No BMS included; direct 24 V compatibility not assumed. | 6899 |
| QR-05 | Energy storage | 6S 20 A BMS listing | 1 | ea | 629 | INR | 1 | 0 | Seller listing snapshot | S12 | 20 A rating not validated for robot current. | 629 |
| QR-05 | Compute | Raspberry Pi 5 4 GB board-only MSRP reference | 1 | ea | 110 | USD | 92.914 | 0 | Manufacturer MSRP conversion; excludes kit/import | S15/S16 | Not a complete compute assembly. | 10220.5 |
| QR-05 | Vision | OAK-D Lite camera listing — optional cost branch | 1 | ea | 36799 | INR | 1 | 0 | Seller list snapshot; page reports GST included | S14 | Optional camera price included, as in the INTERN-01 quadruped cases. Confirm with owner. | 36799 |
| QR-05 | Material | Aluminium structure stock — plate and tube from the Material Estimator takeoff | 3.85 | kg | 430 | INR | 1 | 0 | Market proxy; not exact grade/shape/quote | S09 | Mass from the Material Estimator geometry takeoff (plate + tube) priced at the 6061 plate proxy of INR 430/kg. Tube price is a stand-in; allowances for offcuts are not included. | 1655.5 |
| QR-05 | Manufacturing allowance | CNC time planning allowance | 12 | h | 600 | INR | 1 | 0 | Analyst hours × medium-low guide rate | S10 | Analyst hours set by analogy to INTERN-01 quadruped (12 h for the long-leg case); not a supplier quote. | 7200 |
| QR-05 | Manufacturing allowance | Fabrication/setup allowance | 1 | lot | 3000 | INR | 1 | 0 | Analyst allowance | Estimate | No shop quote. | 3000 |
| QR-05 | Integration allowance | Harness and safety allowance | 1 | lot | 4500 | INR | 1 | 0 | Analyst allowance | Estimate | Not electrical design BOM. | 4500 |
| QR-05 +4 act | Actuation | Four extra actuators for the 12-actuator (3-DOF module) variant — delta only | 4 | ea | 90 | USD | 92.914 | 0 | Manufacturer list snapshot; excludes landing costs | S02 | Add to QR-05 for the variant. Same 10 Nm anchor caveat. Controller or drive delta is not priced. | 33449 |

### BOM Tracker

BOM & Price Tracker — Editable Working Template

Estimate-only category register for QR-01, DA-02, DA-03 and QR-05. Historical reference prices from the INTERN-01 snapshot are carried over as starting points; supplier, part number, current price, quote date and approval are intentionally blank. Do not use for procurement under D-003 HOLD.

| Concept | Reference subtotal (INR) | Tracker subtotal (INR) | Pricing status |  | Yellow cells are editable. Historical values are indicative only; blank categories are genuinely TBD, not zero-cost. Replace reference values only with documented evidence after the programme gate allows it. |
| --- | --- | --- | --- | --- | --- |
| QR-01 | 133428 | 133428 | Estimate baseline / update only after owner gate |  |  |
| DA-02 | 131101 | 131101 | Estimate baseline / update only after owner gate |  |  |
| DA-03 | 169117 | 169117 | Estimate baseline / update only after owner gate |  |  |
| QR-05 | 137801 | 137801 | Estimate baseline / update only after owner gate |  |  |
| QR-05 12-act | 171250 | 171250 | Variant: QR-05 plus 4 extra actuators; controller delta not priced |  |  |

| Concept | Temp category ID | Category | Description / requirement placeholder | Qty | Unit | Reference unit price / edit | Currency | FX to INR | Tax % | Freight INR | Other INR | Extended ex-tax INR | Landed estimate INR | Supplier / vendor | Source or quote URL | Price / quote date | Status | Notes / limitations |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| QR-01 | TMP-001 | Actuation | Makiina medium integrated actuator — comparison anchor, not selection | 8 | ea | 90 | USD | 92.914 | 0 |  |  | 66898 | 66898 |  | https://makiina.com/actuator | 2026-11-28 | Historical estimate | Manufacturer list snapshot; excludes landing costs. Source ID S02. Knee screen torque about 11.5 N·m exceeds the 10 Nm anchor, so the real actuator price is likely higher. Anchor only. |
| QR-01 | TMP-002 | Energy storage | 8 Ah battery scenario, pro-rated from 10 Ah listing | 0.8 | 10Ah-equivalent | 6899 | INR | 1 | 0 |  |  | 5519.2 | 5519.2 |  | https://robu.in/product/li-ion-24v-10ah-6s3p-ebike-battery-pack-no-bms/ | 2026-11-28 | Historical estimate | Analyst pro-rata estimate, not catalog SKU. Source ID S11. 22.2 V nominal; BMS and voltage compatibility require design. |
| QR-01 | TMP-003 | Energy storage | 6S 20 A BMS listing | 1 | ea | 629 | INR | 1 | 0 |  |  | 629 | 629 |  | https://robu.in/product/tdt-li-ion-nmc-6s-22-2v-20a/ | 2026-11-28 | Historical estimate | Seller listing snapshot. Source ID S12. 20 A rating not validated for robot current. |
| QR-01 | TMP-004 | Compute | Raspberry Pi 5 4 GB board-only MSRP reference | 1 | ea | 110 | USD | 92.914 | 0 |  |  | 10220.5 | 10220.5 |  | https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008348-DS-10-raspberry-pi-5-product-brief.pdf | 2026-11-28 | Historical estimate | Manufacturer MSRP conversion; excludes kit/import. Source ID S15/S16. Not a complete compute assembly. |
| QR-01 | TMP-005 | Vision | OAK-D Lite camera listing — optional cost branch | 1 | ea | 36799 | INR | 1 | 0 |  |  | 36799 | 36799 |  | https://robu.in/product/luxonis-oak-d-lite-robotics-camera-with-auto-focus | 2026-11-28 | Historical estimate | Seller list snapshot; page reports GST included. Source ID S14. Optional camera price included, as in the INTERN-01 quadruped cases. Confirm with owner. |
| QR-01 | TMP-006 | Material | Aluminium structure stock — plate and tube from the Material Estimator takeoff | 2.47 | kg | 430 | INR | 1 | 0 |  |  | 1062.1 | 1062.1 |  | https://sachiyasteel.com/blog/aluminium-6061-price-list-per-kg-india-usa/ | 2026-11-28 | Historical estimate | Market proxy; not exact grade/shape/quote. Source ID S09. Mass from the Material Estimator geometry takeoff (plate + tube) priced at the 6061 plate proxy of INR 430/kg. Tube price is a stand-in; allowances for offcuts are not included. |
| QR-01 | TMP-007 | Manufacturing allowance | CNC time planning allowance | 8 | h | 600 | INR | 1 | 0 |  |  | 4800 | 4800 |  | https://brrightsun.com/2026/11/13/cnc-machining-cost-per-hour-india/ | 2026-11-28 | Historical estimate | Analyst hours × medium-low guide rate. Source ID S10. Analyst hours set by analogy to INTERN-01 quadruped (8 h); not a supplier quote. |
| QR-01 | TMP-008 | Manufacturing allowance | Fabrication/setup allowance | 1 | lot | 3000 | INR | 1 | 0 |  |  | 3000 | 3000 |  |  | 2026-11-28 | Historical estimate | Analyst allowance. Source ID Estimate. No shop quote. |
| QR-01 | TMP-009 | Integration allowance | Harness and safety allowance | 1 | lot | 4500 | INR | 1 | 0 |  |  | 4500 | 4500 |  |  | 2026-11-28 | Historical estimate | Analyst allowance. Source ID Estimate. Not electrical design BOM. |
| DA-02 | TMP-010 | Actuation | Makiina medium integrated actuator — comparison anchor, not selection | 8 | ea | 90 | USD | 92.914 | 0 |  |  | 66898 | 66898 |  | https://makiina.com/actuator | 2026-11-28 | Historical estimate | Manufacturer list snapshot; excludes landing costs. Source ID S02. Highest screen torque about 5.0 N·m (shoulder pitch) is within the 10 Nm anchor. |
| DA-02 | TMP-011 | Compute | Raspberry Pi 5 4 GB board-only MSRP reference | 1 | ea | 110 | USD | 92.914 | 0 |  |  | 10220.5 | 10220.5 |  | https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008348-DS-10-raspberry-pi-5-product-brief.pdf | 2026-11-28 | Historical estimate | Manufacturer MSRP conversion; excludes kit/import. Source ID S15/S16. Not a complete compute assembly. |
| DA-02 | TMP-012 | Vision | OAK-D Lite camera listing | 1 | ea | 36799 | INR | 1 | 0 |  |  | 36799 | 36799 |  | https://robu.in/product/luxonis-oak-d-lite-robotics-camera-with-auto-focus | 2026-11-28 | Historical estimate | Seller list snapshot; page reports GST included. Source ID S14. Camera/mast scope; optional if owner removes camera. |
| DA-02 | TMP-013 | Power | 24 V, 10 A, 240 W SMPS listing | 1 | ea | 1732 | INR | 1 | 0 |  |  | 1732 | 1732 |  | https://www.flyrobo.in/24v-10a-smps-industrial-power-supply | 2026-11-28 | Historical estimate | Seller listing snapshot. Source ID S17. No validated system power design. |
| DA-02 | TMP-014 | End effector | Light gripper kit | 2 | ea | 489 | INR | 1 | 0 |  |  | 978 | 978 |  | https://robu.in/product/easymech-mg995-robot-gripper-for-robotic-arm/ | 2026-11-28 | Historical estimate | Seller listing snapshot. Source ID S19. Grip force is not specified. |
| DA-02 | TMP-015 | End effector | MG995 servo for light gripper | 2 | ea | 304.27 | INR | 1 | 0 |  |  | 608.54 | 608.54 |  | https://roboticsdna.in/product/mg995r-180-deg-servo-motor | 2026-11-28 | Historical estimate | Seller listing snapshot; price includes GST. Source ID S20. Hobby/demo servo; not force-qualified. |
| DA-02 | TMP-016 | Material | Aluminium structure stock — plate and tube from the Material Estimator takeoff | 3.64 | kg | 430 | INR | 1 | 0 |  |  | 1565.2 | 1565.2 |  | https://sachiyasteel.com/blog/aluminium-6061-price-list-per-kg-india-usa/ | 2026-11-28 | Historical estimate | Market proxy; not exact grade/shape/quote. Source ID S09. Mass from the Material Estimator geometry takeoff (plate + tube) priced at the 6061 plate proxy of INR 430/kg. Tube price is a stand-in; allowances for offcuts are not included. |
| DA-02 | TMP-017 | Manufacturing allowance | CNC time planning allowance | 8 | h | 600 | INR | 1 | 0 |  |  | 4800 | 4800 |  | https://brrightsun.com/2026/11/13/cnc-machining-cost-per-hour-india/ | 2026-11-28 | Historical estimate | Analyst hours × medium-low guide rate. Source ID S10. Analyst hours set by analogy to INTERN-01 fixed dual arm (6 h); not a supplier quote. |
| DA-02 | TMP-018 | Manufacturing allowance | Fabrication/setup allowance | 1 | lot | 3000 | INR | 1 | 0 |  |  | 3000 | 3000 |  |  | 2026-11-28 | Historical estimate | Analyst allowance. Source ID Estimate. No shop quote. |
| DA-02 | TMP-019 | Integration allowance | Harness and safety allowance | 1 | lot | 4500 | INR | 1 | 0 |  |  | 4500 | 4500 |  |  | 2026-11-28 | Historical estimate | Analyst allowance. Source ID Estimate. Not electrical design BOM. |
| DA-03 | TMP-020 | Actuation | Makiina medium integrated actuator — comparison anchor, not selection | 8 | ea | 90 | USD | 92.914 | 0 |  |  | 66898 | 66898 |  | https://makiina.com/actuator | 2026-11-28 | Historical estimate | Manufacturer list snapshot; excludes landing costs. Source ID S02. Highest screen torque about 5.3 N·m (yaw module under transit shock) is within the 10 Nm anchor. |
| DA-03 | TMP-021 | Drive | 24 V 100 W motor + dual-driver listing | 2 | ea | 11664 | INR | 1 | 0.18 |  |  | 23328 | 27527 |  | https://robokits.co.in/solar-panel-cleaning-robot-parts/motor-and-driver-combo/rhino-24v-25rpm-100w-ig52-dc-motor-with-rhino-mdd20amp-dual-driver-2-channels | 2026-11-28 | Historical estimate | Seller listing ex-GST plus 18% tax sensitivity. Source ID S18. Counted conservatively as in INTERN-01 mobile case. May double count if wheel drive is already among the 8 actuators. |
| DA-03 | TMP-022 | Energy storage | 22.2 V 10 Ah pack listing | 1 | ea | 6899 | INR | 1 | 0 |  |  | 6899 | 6899 |  | https://robu.in/product/li-ion-24v-10ah-6s3p-ebike-battery-pack-no-bms/ | 2026-11-28 | Historical estimate | Seller listing snapshot. Source ID S11. No BMS included; direct 24 V compatibility not assumed. |
| DA-03 | TMP-023 | Energy storage | 6S 20 A BMS listing | 1 | ea | 629 | INR | 1 | 0 |  |  | 629 | 629 |  | https://robu.in/product/tdt-li-ion-nmc-6s-22-2v-20a/ | 2026-11-28 | Historical estimate | Seller listing snapshot. Source ID S12. 20 A rating not validated for robot current. |
| DA-03 | TMP-024 | Compute | Raspberry Pi 5 4 GB board-only MSRP reference | 1 | ea | 110 | USD | 92.914 | 0 |  |  | 10220.5 | 10220.5 |  | https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008348-DS-10-raspberry-pi-5-product-brief.pdf | 2026-11-28 | Historical estimate | Manufacturer MSRP conversion; excludes kit/import. Source ID S15/S16. Not a complete compute assembly. |
| DA-03 | TMP-025 | Vision | OAK-D Lite camera listing | 1 | ea | 36799 | INR | 1 | 0 |  |  | 36799 | 36799 |  | https://robu.in/product/luxonis-oak-d-lite-robotics-camera-with-auto-focus | 2026-11-28 | Historical estimate | Seller list snapshot; page reports GST included. Source ID S14. Camera/mast scope. |
| DA-03 | TMP-026 | End effector | Light gripper kit | 2 | ea | 489 | INR | 1 | 0 |  |  | 978 | 978 |  | https://robu.in/product/easymech-mg995-robot-gripper-for-robotic-arm/ | 2026-11-28 | Historical estimate | Seller listing snapshot. Source ID S19. Grip force is not specified. |
| DA-03 | TMP-027 | End effector | MG995 servo for light gripper | 2 | ea | 304.27 | INR | 1 | 0 |  |  | 608.54 | 608.54 |  | https://roboticsdna.in/product/mg995r-180-deg-servo-motor | 2026-11-28 | Historical estimate | Seller listing snapshot; price includes GST. Source ID S20. Hobby/demo servo; not force-qualified. |
| DA-03 | TMP-028 | Material | Aluminium structure stock — plate and tube from the Material Estimator takeoff | 6.18 | kg | 430 | INR | 1 | 0 |  |  | 2657.4 | 2657.4 |  | https://sachiyasteel.com/blog/aluminium-6061-price-list-per-kg-india-usa/ | 2026-11-28 | Historical estimate | Market proxy; not exact grade/shape/quote. Source ID S09. Mass from the Material Estimator geometry takeoff (plate + tube) priced at the 6061 plate proxy of INR 430/kg. Tube price is a stand-in; allowances for offcuts are not included. |
| DA-03 | TMP-029 | Manufacturing allowance | CNC time planning allowance | 14 | h | 600 | INR | 1 | 0 |  |  | 8400 | 8400 |  | https://brrightsun.com/2026/11/13/cnc-machining-cost-per-hour-india/ | 2026-11-28 | Historical estimate | Analyst hours × medium-low guide rate. Source ID S10. Analyst hours set by analogy to INTERN-01 mobile dual arm (20 h) scaled by mass; not a supplier quote. |
| DA-03 | TMP-030 | Manufacturing allowance | Fabrication/setup allowance | 1 | lot | 3000 | INR | 1 | 0 |  |  | 3000 | 3000 |  |  | 2026-11-28 | Historical estimate | Analyst allowance. Source ID Estimate. No shop quote. |
| DA-03 | TMP-031 | Integration allowance | Harness and safety allowance | 1 | lot | 4500 | INR | 1 | 0 |  |  | 4500 | 4500 |  |  | 2026-11-28 | Historical estimate | Analyst allowance. Source ID Estimate. Not electrical design BOM. |
| QR-05 | TMP-032 | Actuation | Makiina medium integrated actuator — comparison anchor, not selection | 8 | ea | 90 | USD | 92.914 | 0 |  |  | 66898 | 66898 |  | https://makiina.com/actuator | 2026-11-28 | Historical estimate | Manufacturer list snapshot; excludes landing costs. Source ID S02. Knee screen torque about 22.6 N·m (12-DOF) is well above the 10 Nm anchor, so the real actuator price is likely much higher. Anchor only. |
| QR-05 | TMP-033 | Energy storage | 22.2 V 10 Ah pack listing | 1 | ea | 6899 | INR | 1 | 0 |  |  | 6899 | 6899 |  | https://robu.in/product/li-ion-24v-10ah-6s3p-ebike-battery-pack-no-bms/ | 2026-11-28 | Historical estimate | Seller listing snapshot. Source ID S11. No BMS included; direct 24 V compatibility not assumed. |
| QR-05 | TMP-034 | Energy storage | 6S 20 A BMS listing | 1 | ea | 629 | INR | 1 | 0 |  |  | 629 | 629 |  | https://robu.in/product/tdt-li-ion-nmc-6s-22-2v-20a/ | 2026-11-28 | Historical estimate | Seller listing snapshot. Source ID S12. 20 A rating not validated for robot current. |
| QR-05 | TMP-035 | Compute | Raspberry Pi 5 4 GB board-only MSRP reference | 1 | ea | 110 | USD | 92.914 | 0 |  |  | 10220.5 | 10220.5 |  | https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008348-DS-10-raspberry-pi-5-product-brief.pdf | 2026-11-28 | Historical estimate | Manufacturer MSRP conversion; excludes kit/import. Source ID S15/S16. Not a complete compute assembly. |
| QR-05 | TMP-036 | Vision | OAK-D Lite camera listing — optional cost branch | 1 | ea | 36799 | INR | 1 | 0 |  |  | 36799 | 36799 |  | https://robu.in/product/luxonis-oak-d-lite-robotics-camera-with-auto-focus | 2026-11-28 | Historical estimate | Seller list snapshot; page reports GST included. Source ID S14. Optional camera price included, as in the INTERN-01 quadruped cases. Confirm with owner. |
| QR-05 | TMP-037 | Material | Aluminium structure stock — plate and tube from the Material Estimator takeoff | 3.85 | kg | 430 | INR | 1 | 0 |  |  | 1655.5 | 1655.5 |  | https://sachiyasteel.com/blog/aluminium-6061-price-list-per-kg-india-usa/ | 2026-11-28 | Historical estimate | Market proxy; not exact grade/shape/quote. Source ID S09. Mass from the Material Estimator geometry takeoff (plate + tube) priced at the 6061 plate proxy of INR 430/kg. Tube price is a stand-in; allowances for offcuts are not included. |
| QR-05 | TMP-038 | Manufacturing allowance | CNC time planning allowance | 12 | h | 600 | INR | 1 | 0 |  |  | 7200 | 7200 |  | https://brrightsun.com/2026/11/13/cnc-machining-cost-per-hour-india/ | 2026-11-28 | Historical estimate | Analyst hours × medium-low guide rate. Source ID S10. Analyst hours set by analogy to INTERN-01 quadruped (12 h for the long-leg case); not a supplier quote. |
| QR-05 | TMP-039 | Manufacturing allowance | Fabrication/setup allowance | 1 | lot | 3000 | INR | 1 | 0 |  |  | 3000 | 3000 |  |  | 2026-11-28 | Historical estimate | Analyst allowance. Source ID Estimate. No shop quote. |
| QR-05 | TMP-040 | Integration allowance | Harness and safety allowance | 1 | lot | 4500 | INR | 1 | 0 |  |  | 4500 | 4500 |  |  | 2026-11-28 | Historical estimate | Analyst allowance. Source ID Estimate. Not electrical design BOM. |
| QR-05 +4 act | TMP-041 | Actuation | Four extra actuators for the 12-actuator (3-DOF module) variant — delta only | 4 | ea | 90 | USD | 92.914 | 0 |  |  | 33449 | 33449 |  | https://makiina.com/actuator | 2026-11-28 | Historical estimate | Manufacturer list snapshot; excludes landing costs. Source ID S02. Add to QR-05 for the variant. Same 10 Nm anchor caveat. Controller or drive delta is not priced. |
| DA-02 | TMP-042 | Flat stock | Plate / base, secondary gussets and covers; exact thickness and grade TBD |  | kg |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| DA-02 | TMP-043 | Extrusion / tube | Arm links and structural tube; profile, alloy and length TBD |  | m |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| DA-02 | TMP-044 | Machined interfaces | Shoulder, elbow, wrist and gripper interface parts; drawing TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| DA-02 | TMP-045 | Bearings / bushings | Joint support and bearing sets (2 arms × 4 DOF); sizes and load ratings TBD |  | set |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| DA-02 | TMP-046 | Fasteners | Metric fastener assortment; grades and quantities TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| DA-02 | TMP-047 | Power protection | Fuse, disconnect, E-stop and protection devices; ratings TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| DA-02 | TMP-048 | Cable / connectors | Power and signal harness; length and connector series TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-01 | TMP-049 | Flat stock | Body / hip plates and foot plates; exact grade and thickness TBD |  | kg |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-01 | TMP-050 | Extrusion / tube | Upper and lower leg links and body rails; section and length TBD |  | m |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-01 | TMP-051 | Machined interfaces | Hip and knee brackets / adapters; drawings TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-01 | TMP-052 | Bearings / bushings | 8 joint bearing/support sets; sizes TBD |  | set |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-01 | TMP-053 | Fasteners | Joint and chassis fastener set; specification TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-01 | TMP-054 | Foot pads | Ground-contact material and geometry TBD |  | set |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-01 | TMP-055 | Power protection | Fuse, disconnect, E-stop and protection devices; ratings TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-01 | TMP-056 | Cable / connectors | Moving-leg harness and strain relief; route TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-01 | TMP-057 | Thermal / cooling | Actuator and compute thermal provisions; loads TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| DA-03 | TMP-058 | Flat stock | Base, torso, mounting and cover plate stock; grade/thickness TBD |  | kg |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| DA-03 | TMP-059 | Extrusion / tube | Chassis rails and arm links; section and length TBD |  | m |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| DA-03 | TMP-060 | Machined interfaces | Shoulder, torso, wheel and arm mount interfaces; drawings TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| DA-03 | TMP-061 | Bearings / bushings | Arm and drive support bearings; sizes TBD |  | set |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| DA-03 | TMP-062 | Fasteners | Chassis / arm / wheel fasteners; specification TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| DA-03 | TMP-063 | Wheels / tyres | Driven and caster/support wheels; diameter and traction TBD |  | set |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| DA-03 | TMP-064 | Drive couplings | Hub, coupling and brake elements; interface TBD |  | set |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| DA-03 | TMP-065 | Power protection | Main fuse, contactor, E-stop and distribution; ratings TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| DA-03 | TMP-066 | Cable / connectors | Articulated arm and mobile-base harness; lengths TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| DA-03 | TMP-067 | Cooling / enclosure | Compute enclosure and thermal management; dimensions TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-05 | TMP-068 | Flat stock | Body, hip, foot and module-plate stock; grade/thickness TBD |  | kg |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-05 | TMP-069 | Extrusion / tube | Leg links and body rails; section and length TBD |  | m |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-05 | TMP-070 | Machined interfaces | Hip, knee and foot adapters; module cross-section/layout TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-05 | TMP-071 | Bearings / bushings | Joint bearing/support sets for 8 (or 12) actuators; load ratings TBD |  | set |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-05 | TMP-072 | Fasteners | Chassis, joint and foot fasteners; grade TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-05 | TMP-073 | Foot pads | Ground-contact material and geometry TBD |  | set |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-05 | TMP-074 | Module interface | Leg-module latches, mechanical interface and connectors; not yet defined |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-05 | TMP-075 | Power protection | Fuse, disconnect, E-stop and protection devices; ratings TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-05 | TMP-076 | Cable / connectors | Moving-leg harness, strain relief and module connectors; route TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |
| QR-05 | TMP-077 | Cooling / enclosure | Compute and power enclosure / thermal management TBD |  | lot |  | INR |  |  |  |  |  |  |  |  |  | Not priced / TBD |  |

### Material Estimator

Material Mass & Cost Estimator

Geometry-only takeoff for the four concept paper scenarios. Plate stock proxy is INR 430/kg (historical estimate); no tube/extrusion rate is assumed. Dimensions are analyst inputs taken from the concept paper drafts (ASSUMED / ESTIMATE), not approved drawings or material selections.

| Concept | Item / scenario | Shape | Qty | Length mm | Width / OD mm | Thickness / wall mm | Density kg/m³ | Rate INR/kg | Calculated mass kg | Estimated material cost INR | Evidence / assumptions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| QR-01 | Two body panels (top, bottom) 300×250×3 | PLATE | 2 | 300 | 250 | 3 | 2700 | 430 | 1.215 | 522.45 | Body footprint 300×250 from the paper draft; 3 mm thickness is an analyst assumption. |
| QR-01 | Two body side panels 300×200×2 | PLATE | 2 | 300 | 200 | 2 | 2700 | 430 | 0.648 | 278.64 | Body height 200 mm from the paper draft; 2 mm panel is an assumption. |
| QR-01 | Eight joint bracket plates 50×40×4 | PLATE | 8 | 50 | 40 | 4 | 2700 | 430 | 0.173 | 74.304 | One bracket per hip and knee actuator (8); size is a placeholder. |
| QR-01 | Leg tube, 4 legs × (130 thigh + 150 shank) = 1120 mm, 20×20×2 | SQUARE_TUBE | 1 | 1120 | 20 | 2 | 2700 |  | 0.435 |  | Thigh 130 mm and shank 150 mm from the concept model. Section 20×20×2 follows the INTERN-01 leg scenarios. Tube price blank. |
| DA-02 | Base plate 300×250×8 | PLATE | 1 | 300 | 250 | 8 | 2700 | 430 | 1.62 | 696.6 | Base 300×250 mm from the paper draft; 8 mm thickness is an assumption. |
| DA-02 | Two torso side panels 550×250×2 | PLATE | 2 | 550 | 250 | 2 | 2700 | 430 | 1.485 | 638.55 | Torso height 550 mm from the paper draft; 2 mm is an assumption. |
| DA-02 | Four shoulder / elbow bracket plates 80×60×5 | PLATE | 4 | 80 | 60 | 5 | 2700 | 430 | 0.259 | 111.456 | Placeholder brackets for shoulder yaw/pitch and elbow mounts. |
| DA-02 | Two arm tube runs, 175 + 100 + 75 = 350 mm each, 20×20×2 | SQUARE_TUBE | 1 | 700 | 20 | 2 | 2700 |  | 0.272 |  | Link split 175/100/75 mm from the paper draft, two arms. Tube price blank. |
| DA-03 | Base plate 400×450×5 | PLATE | 1 | 450 | 400 | 5 | 2700 | 430 | 2.43 | 1044.9 | Base 400×450 mm from the paper draft; 5 mm thickness is an assumption. |
| DA-03 | Torso / mast panels 2 × 350×300×2 | PLATE | 2 | 350 | 300 | 2 | 2700 | 430 | 1.134 | 487.62 | Panel size is a placeholder; torso dimensions are not fixed in the draft. |
| DA-03 | Battery and electronics tray 250×150×3 | PLATE | 1 | 250 | 150 | 3 | 2700 | 430 | 0.304 | 130.613 | Placeholder for the 6S4P pack (about 21.6 V, 10 Ah) and compute tray. |
| DA-03 | Chassis perimeter rails 2×450 + 2×400 = 1700 mm, 40×40×3 | SQUARE_TUBE | 1 | 1700 | 40 | 3 | 2700 |  | 2.038 |  | Rails follow the base perimeter. Rail section follows the INTERN-01 mobile base. Tube price blank. |
| DA-03 | Two arm tube runs, 350 mm each, 20×20×2 | SQUARE_TUBE | 1 | 700 | 20 | 2 | 2700 |  | 0.272 |  | Same link lengths as DA-02. Tube price blank. |
| QR-05 | Two body panels (top, bottom) 420×260×3 | PLATE | 2 | 420 | 260 | 3 | 2700 | 430 | 1.769 | 760.687 | Body 420×260 mm from the paper draft; 3 mm is an assumption. |
| QR-05 | Two body side panels 420×250×2 | PLATE | 2 | 420 | 250 | 2 | 2700 | 430 | 1.134 | 487.62 | Body height 250 mm from the paper draft; 2 mm is an assumption. |
| QR-05 | Four leg-module interface plates 80×80×6 | PLATE | 4 | 80 | 80 | 6 | 2700 | 430 | 0.415 | 178.33 | Module interface uses a 50×50 mm bolt pattern; plate size and thickness are assumptions. Latching is undefined. |
| QR-05 | Leg tube, 4 legs × (160 thigh + 180 shank) = 1360 mm, 20×20×2 | SQUARE_TUBE | 1 | 1360 | 20 | 2 | 2700 |  | 0.529 |  | Thigh 160 mm and shank 180 mm from the paper draft. Tube price blank. |

| Concept | Plate+Tube mass kg | Plate-priced cost INR | Note |
| --- | --- | --- | --- |
| QR-01 | 2.471 | 875.394 | Tube rate missing; plate cost is partial. Tube is carried into the cost baseline at the plate proxy as a planning stand-in. |
| DA-02 | 3.636 | 1446.61 | Tube rate missing; plate cost is partial. Tube is carried into the cost baseline at the plate proxy as a planning stand-in. |
| DA-03 | 6.178 | 1663.13 | Tube rate missing; plate cost is partial. Tube is carried into the cost baseline at the plate proxy as a planning stand-in. |
| QR-05 | 3.847 | 1426.64 | Tube rate missing; plate cost is partial. Tube is carried into the cost baseline at the plate proxy as a planning stand-in. |

### Torque Sensitivity

Joint Torque Sensitivity Screens

Formula-driven paper screens. Static torques come from the concept paper drafts (ESTIMATE / ASSUMED). DAF / headroom multipliers are sensitivities, not certified safety factors. Joint axes, poses, payloads and continuous-duty needs remain to be confirmed. Actuator stand-ins named in the drafts are not selections.

| Concept | Joint / scenario | Robot or scenario mass kg | Payload kg | Perp. lever arm mm | Gravity torque input Nm | Inertia kg·m² | Angular accel rad/s² | DAF / headroom | Static torque Nm | Inertial torque Nm | Screen torque Nm | Interpretation / limits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DA-02 | Shoulder pitch — 0.1 kg payload per arm | 10.6 | 0.1 |  | 2.297 | 0.06 | 10 | 1.5 | 2.297 | 0.598 | 4.343 | Scaled from the 0.2 kg case by removing 0.1 kg at 350 mm reach. Analyst scaling. |
| DA-02 | Shoulder pitch — 0.2 kg payload per arm | 10.6 | 0.2 |  | 2.64 | 0.072 | 10 | 1.5 | 2.64 | 0.72 | 5.04 | Static 2.64 N·m and peak 3.36 N·m from the draft; inertia back-calculated from the peak at 10 rad/s². |
| DA-02 | Shoulder pitch — 0.2 kg payload, DAF 2.0 | 10.6 | 0.2 |  | 2.64 | 0.072 | 10 | 2 | 2.64 | 0.72 | 6.72 | Sensitivity only; DAF 2.0 is not a validated impact factor. |
| DA-02 | Shoulder yaw — vertical-axis idealisation | 10.6 | 0.2 |  | 0 | 0.071 | 10 | 1.5 | 0 | 0.714 | 1.071 | Gravity taken as zero about the vertical axis; inertial screen only. Inertia back-calculated from the draft (1.07 N·m with 1.5×). |
| DA-02 | Elbow pitch | 10.6 | 0.2 |  | 0.795 | 0.011 | 10 | 1.5 | 0.795 | 0.113 | 1.362 | Static 0.795 N·m, peak 0.908 N·m from the draft. |
| DA-02 | Wrist pitch | 10.6 | 0.2 |  | 0.206 | 0.001 | 10 | 1.5 | 0.206 | 0.014 | 0.33 | Static 0.206 N·m, peak 0.220 N·m from the draft. |
| DA-03 | Elbow pitch — transit shock ×2 | 16.1 | 0.2 |  | 0.795 | 0 | 0 | 2 | 0.795 | 0 | 1.59 | Same arm masses as DA-02; ×2 shock allowance while the base moves. Elbow screen 1.59 N·m in the draft. |
| DA-03 | Wrist pitch — transit shock ×2 | 16.1 | 0.2 |  | 0.206 | 0 | 0 | 2 | 0.206 | 0 | 0.412 | Same arm masses as DA-02; ×2 shock allowance. Wrist screen 0.41 N·m in the draft. |
| DA-03 | Yaw module bearing moment — transit shock ×2 | 16.1 | 0.2 |  | 2.64 | 0 | 0 | 2 | 2.64 | 0 | 5.28 | Rigid horizontal upper arm, so there is no shoulder pitch joint. Bearing moment 2.64 N·m static from the draft; this is the highest DA-03 joint need. |
| QR-01 | Knee — static | 6.3 | 0 |  | 3.84 | 0 | 0 | 1 | 3.84 | 0 | 3.84 | Static 3.84 N·m from the draft (concept model thigh 130 mm / shank 150 mm). Static only. |
| QR-01 | Knee — DAF 1.5 | 6.3 | 0 |  | 3.84 | 0 | 0 | 1.5 | 3.84 | 0 | 5.76 | Planning headroom only. |
| QR-01 | Knee — DAF 3.0 (2× peak × 1.5) | 6.3 | 0 |  | 3.84 | 0 | 0 | 3 | 3.84 | 0 | 11.52 | Draft peak is 7.69 N·m (about 2× static); with 1.5× planning headroom the screen is about 11.5 N·m. Exceeds the 10 Nm price anchor. |
| QR-01 | Hip — DAF 3.0 (2× peak × 1.5) | 6.3 | 0 |  | 2.07 | 0 | 0 | 3 | 2.07 | 0 | 6.21 | Draft hip screen about 6.2 N·m; static back-calculated from it. |
| QR-05 | Knee, 12-DOF — static | 10.4 | 0 |  | 7.52 | 0 | 0 | 1 | 7.52 | 0 | 7.52 | Static 7.52 N·m from the draft (thigh 160 mm / shank 180 mm). |
| QR-05 | Knee, 12-DOF — DAF 3.0 (2× peak × 1.5) | 10.4 | 0 |  | 7.52 | 0 | 0 | 3 | 7.52 | 0 | 22.56 | Draft peak 15.0 N·m; screen about 22.5 N·m. Far above the 10 Nm price anchor. |
| QR-05 | Abduction, 12-DOF — DAF 3.0 | 10.4 | 0 |  | 6.68 | 0 | 0 | 3 | 6.68 | 0 | 20.04 | Static 6.68 N·m, peak 13.4 N·m in the draft; screen about 20.0 N·m. |
| QR-05 | Hip pitch, 12-DOF — DAF 3.0 | 10.4 | 0 |  | 3.34 | 0 | 0 | 3 | 3.34 | 0 | 10.02 | Static 3.34 N·m, peak 6.7 N·m in the draft; screen about 10.0 N·m. |
| QR-05 | Knee, 8-DOF — DAF 3.0 | 8.5 | 0 |  | 6.26 | 0 | 0 | 3 | 6.26 | 0 | 18.78 | Static 6.26 N·m, peak 12.5 N·m in the draft; screen about 18.8 N·m. Mass about 8.5 kg for the 8-DOF case. |

| Concept | Highest screen torque Nm | Against 10 Nm price anchor |
| --- | --- | --- |
| QR-01 | 11.52 | Above the anchor |
| DA-02 | 6.72 | Within the anchor |
| DA-03 | 5.28 | Within the anchor |
| QR-05 | 22.56 | Above the anchor |

### Structural Screens

Conditional Structural Member Screens

Idealised beam / section calculations only for the QR-01, DA-02, DA-03 and QR-05 paper cases. 6082-T6 properties are a conditional data-sheet reference, not a material selection or design allowable; geometry, temper, joint details and load paths need engineering confirmation.

| Section reference | Outer b mm | Wall t mm | Area mm² | Second moment I mm⁴ | Section modulus Z mm³ |  | Conditional material property | Value |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20×20×2 square tube | 20 | 2 | 144 | 7872 | 787.2 |  | Density kg/m³ | 2700 |
| 40×40×3 square tube | 40 | 3 | 444 | 101972 | 5098.6 |  | Young's modulus MPa | 70000 |
|  |  |  |  |  |  |  | 0.2% proof stress MPa | 310 |
|  |  |  |  |  |  |  | Source: thyssenkrupp 6082 datasheet; verify product form, temper and certification before use. |  |

| Concept | Idealisation | Section reference | Mass kg | Input torque Nm | Span / length mm | Rails / load paths | DAF | Static moment Nm | Moment incl. DAF Nm | Bending stress MPa | Deflection mm | Stress / 310 MPa (reference only) | Source of inputs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DA-02 | Cantilever point mass | 20×20×2 | 1 |  | 175 | 1 | 1.5 | 1.717 | 2.575 | 3.271 | 0.048 | 0.011 | Elbow module, forearm, wrist, gripper and 0.2 kg payload (1.0 kg) carried at the end of the 175 mm upper-arm link. |
| DA-03 | Cantilever point mass | 20×20×2 | 1 |  | 175 | 1 | 2 | 1.717 | 3.433 | 4.362 | 0.064 | 0.014 | Same 1.0 kg at 175 mm; DAF 2.0 for transit shock. Rigid horizontal upper arm. |
| QR-01 | Joint torque input | 20×20×2 |  | 11.52 | 150 | 1 | 1 | 11.52 | 11.52 | 14.634 |  | 0.047 | Knee screen 11.5 N·m applied as a bending moment over the 150 mm shank. Mass column not used. |
| QR-05 | Joint torque input | 20×20×2 |  | 22.56 | 180 | 1 | 1 | 22.56 | 22.56 | 28.659 |  | 0.092 | 12-DOF knee screen 22.6 N·m over the 180 mm shank. Mass column not used. |
| QR-05 | Joint torque input | 20×20×2 |  | 18.78 | 180 | 1 | 1 | 18.78 | 18.78 | 23.857 |  | 0.077 | 8-DOF knee screen 18.8 N·m over the 180 mm shank. Mass column not used. |
| DA-03 | Two-rail simply-supported UDL | 40×40×3 | 16.1 |  | 450 | 2 | 2 | 4.442 | 8.884 | 1.742 | 0.026 | 0.006 | Whole robot mass 16.1 kg (with payload) spread over two 450 mm side rails; DAF 2.0 is a sensitivity. |

Interpretation: calculated stress and deflection refer only to idealised member models. Ratios to a typical proof stress are not safety factors. Excluded: local buckling, section orientation/weak-axis effects, holes, joints, bolts, welds, fatigue, impact, torsion, stress concentrations, manufacturing tolerances, corrosion, load sharing and dynamic resonance. Do not infer a structural pass from low nominal beam stress.

### Drive & Stability

Drive, Support Load & Tip-Moment Sensitivity

DA-03 wheel-drive, tip-moment and support-load sensitivities, plus QR-01 and QR-05 foot loads. Sensitivity calculations, not performance or safety validation. Rolling resistance, efficiency, slope, acceleration and DAF are analyst assumptions; wheel loading, traction and robot COM are unknown.

| Robot mass kg | Slope deg | Accel m/s² | Crr | Wheel radius m | Drivetrain efficiency | Drive DAF | Gravity m/s² | Torque per side Nm incl. DAF | Wheel speed rpm | Linear speed m/s | Concept / scenario |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 16.1 | 5 | 0.3 | 0.03 | 0.05 | 1 | 1.5 | 9.81 | 0.874 | 95.5 | 0.5 | DA-03 draft case (η = 1.0) |
| 16.1 | 5 | 0.3 | 0.03 | 0.05 | 0.75 | 1.5 | 9.81 | 1.166 | 95.5 | 0.5 | DA-03 same case, η = 0.75 |
| 20 | 5 | 0.5 | 0.05 | 0.05 | 0.75 | 1.5 | 9.81 | 1.844 | 95.5 | 0.5 | DA-03 stress case: 20 kg, 0.5 m/s², Crr 0.05 |

| Robot mass kg | Support dimension mm | COM offset from center mm | g m/s² | Arm shoulder moment, both arms Nm | Restoring moment Nm | Arm/restoring ratio | Notes | Concept |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 16.1 | 300 | 0 | 9.81 | 5.28 | 23.691 | 0.223 | DA-03 — fore-aft support 300 mm (wheel contacts ±150 mm); two arms, 0.2 kg payload each, 2.64 N·m each at full reach. | DA-03 |
| 16.1 | 300 | 50 | 9.81 | 5.28 | 15.794 | 0.334 | DA-03 — 50 mm forward COM shift sensitivity. | DA-03 |
| 16.1 | 300 | 100 | 9.81 | 5.28 | 7.897 | 0.669 | DA-03 — 100 mm forward COM shift sensitivity. | DA-03 |
| 10.6 | 250 | 0 | 9.81 | 5.28 | 12.998 | 0.406 | DA-02 — base 300×250; tip about the 250 mm side if not bolted down. Mass includes head. | DA-02 |
| 10.6 | 250 | 50 | 9.81 | 5.28 | 7.799 | 0.677 | DA-02 — 50 mm forward COM shift sensitivity. | DA-02 |
| 14.5 | 250 | 0 | 9.81 | 5.28 | 17.781 | 0.297 | DA-02 — steel base option adds about 3.9 kg. Bolting the base to a bench would remove this case. | DA-02 |

| Concept | Estimated mass kg | Payload kg | Total weight N | Equal 4-foot load N/foot | Conservative one-leg load N |
| --- | --- | --- | --- | --- | --- |
| QR-01 | 6.3 | 0.8 | 69.651 | 17.413 | 69.651 |
| QR-05 8-DOF | 8.5 | 1 | 93.195 | 23.299 | 93.195 |
| QR-05 12-DOF | 10.4 | 1 | 111.834 | 27.959 | 111.834 |

| Robot weight N | Friction μ | Half track mm | Half wheelbase mm | Scrub moment, turn in place Nm | Force per side N | Torque per side Nm | Torque per side incl. DAF Nm | Drive DAF | Wheel radius m | Scenario |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 157.9 | 0.5 | 190 | 150 | 19.112 | 50.294 | 2.515 | 3.772 | 1.5 | 0.05 | DA-03 turn in place, μ = 0.5 (draft) |
| 157.9 | 0.8 | 190 | 150 | 30.579 | 80.471 | 4.024 | 6.035 | 1.5 | 0.05 | DA-03 turn in place, μ = 0.8 (sticky floor sensitivity) |

Drive torque formula: τ/side = m[g·sin(θ) + a + Crr·g·cos(θ)]·r /(2η) × DAF. The first row reproduces the draft DA-03 case (16.1 kg, 5°, 0.3 m/s², Crr 0.03, r 50 mm, DAF 1.5; η = 1) at about 0.87 N·m per side; with η = 0.75 it rises to about 1.17 N·m. Turn-in-place scrub assumes the weight is shared equally over four wheels at ±190 mm track and ±150 mm wheelbase contacts. Tip-moment rows compare the shoulder moment of both arms with an idealised restoring moment only; arm mass/COM shifts, dynamic acceleration, uneven floor and support geometry are omitted. DA-02 support dimension (base 300×250) and shoulder spacing 600 mm are unresolved in the draft. Stance margin for QR-05 on three feet is zero unless the body shifts about 30–42 mm.

### Inputs & Sources

Inputs, Assumptions & Source Register

Workbook generated 2026-12-18 from the INTERN-01 workbook format. Governing repository files define the scope. Historical pricing is carried forward for comparison only and is not live-verified.

| ID | Source / assumption | Value / treatment used | Maturity / limitation | Reference URL | Access / snapshot date |
| --- | --- | --- | --- | --- | --- |
| GOV-01 | Kritva mechanical CAD workflow policy | D-003 HOLD remains active for robot-level CAD, CAD-derived mass, FEA, component selection, final BOM, quotes, procurement, fabrication, prototype and design freeze. | Governing repo policy; owner decision required to change scope. | https://github.com/KritvaOS/kritva-mechanical/blob/main/docs/CAD_WORKFLOW.md | Checked 2026-12-13 |
| GOV-02 | Kritva program decision log | D-003 Accepted; D-052 only releases actuator workstreams; D-202 confirms D-003 stays active for robot CAD/BOM/quotes/procurement/fabrication. | Programme decision record overrides informal interpretation. | https://github.com/KritvaOS/kritva-program/blob/main/v2/DECISIONS.md | Checked 2026-12-13 |
| GOV-03 | Intern assignments / feasibility scope | INTERN-02 owns QR-01, DA-02, DA-03, QR-05; allowed work is paper calculations, estimates, documentation, sketches. | No CAD, final BOM, quotes or procurement. | https://github.com/KritvaOS/kritva-mechanical/blob/main/feasibility/INTERN_ASSIGNMENTS.md | Checked 2026-12-13 |
| GOV-04 | Design guidelines | Paper feasibility; material/process options only. Do not finalize material grade, supplier, manufacturing method or cost. | All geometry/loads/price estimates labelled proposed or assumed. | https://github.com/KritvaOS/kritva-mechanical/blob/main/feasibility/DESIGN_GUIDELINES.md | Checked 2026-12-13 |
| GOV-05 | INTERN-01 estimate method (price source for this workbook) | Week 3/4 cost scenarios, pricing snapshot, price sources, currency and assumptions, reused as the price basis. | Revised 2026-12-05; price snapshot 2026-11-28. | https://github.com/KritvaOS/kritva-mechanical/blob/main/feasibility/interns/INTERN-01/WEEK3_ESTIMATE_METHOD.md | Revised 2026-12-05 |
| GOV-06 | INTERN-01 source register | S01–S22 technical and cost anchors; FX USD/INR 92.9139 on 2026-11-27. | Vendor listings and market proxies are not quotations; foreign shipping/customs excluded. | https://github.com/KritvaOS/kritva-mechanical/blob/main/feasibility/interns/INTERN-01/WEEK3_SOURCE_REGISTER.md | Snapshot 2026-11-28 |
| MAT-01 | 6061 / 6082 aluminum density input | 2700 kg/m³ used for plate and tube mass arithmetic. | Density-based takeoff only; not proof of strength or material selection. | https://www.aalco.co.uk/datasheets/Aluminium-Alloy-6061-T6-Extrusions_145.ashx | Repo source S07; reviewed in source register |
| MAT-02 | 6082-T6 typical elastic / proof data | E = 70 GPa; proof stress = 310 MPa, used only for illustrative stress ratio. | Must verify product form, temper, thickness, certification and applicable design allowable before any engineering use. | https://d2zo35mdb530wx.cloudfront.net/_legacy/UCPthyssenkruppBAMXUK/assets.files/material-data-sheets/aluminium/6082.pdf | Datasheet dated 2016 |
| COST-01 | Planning USD/INR conversion | ₹92.9139 per USD. | Historical conversion from source register; replace only with dated documented FX rate in a separately approved estimate. | https://lawnut.com/usd-inr-reference-rate-today | Reference 2026-11-27 |
| COST-02 | 6061 plate/sheet price proxy | ₹430/kg used in historic cost scenarios. | Not exact tube/extrusion pricing; workbook intentionally leaves tube rate blank. | https://sachiyasteel.com/blog/aluminium-6061-price-list-per-kg-india-usa/ | Price source updated 2026-05-30; snapshot used in repo |
| COST-03 | CNC machine-time proxy | ₹600/hour with estimated hours per concept. | Guide rate and analyst hours, not a shop quotation or process plan. | https://brrightsun.com/2026/11/13/cnc-machining-cost-per-hour-india/ | Source register reviewed 2026-12-05 |
| ASSUMP-01 | Gravity | 9.81 m/s². | Nominal constant used across paper calculations. | — | Workbook 2026-12-13 |
| ASSUMP-02 | Headroom factors | 1.5× and 2.0× sensitivity values only. | Not approved safety factors / not an actuator margin policy. | — | Workbook 2026-12-13 |
| ASSUMP-03 | Geometry takeoff | Plate and tube sizes from the paper drafts (body, base, links); thickness and tube section are analyst inputs. Mass priced at the 6061 plate proxy. | Not drawings; no offcut allowance; tube price is a stand-in. | — | Workbook 2026-12-18 |
| ASSUMP-04 | Single actuator price anchor | Makiina medium actuator, USD 90, 10 Nm class, applied to all actuators. | QR-01 (11.6 N·m) and QR-05 (22.6 N·m) screens exceed 10 Nm; real prices are probably higher. | — | Workbook 2026-12-18 |
| ASSUMP-05 | BOM state | Category-level tracker with historical reference prices and blank quote/supplier fields. | Do not create a procurement-ready BOM or contact vendors until D-003 scope is formally changed. | — | Workbook 2026-12-18 |
| ASSUMP-06 | Optional camera and DA-03 drive | Camera line included in all four subtotals; two wheel-drive combos included for DA-03. | Owner to confirm. Drive line may double count if wheel drive is already among the 8 actuators. | — | Workbook 2026-12-18 |
| ASSUMP-07 | CNC hours and allowances | 8 h QR-01, 8 h DA-02, 14 h DA-03, 12 h QR-05 at ₹600/h; ₹3,000 fabrication and ₹4,500 harness lots. | Hours set by analogy to INTERN-01 cases; not a process plan. | — | Workbook 2026-12-18 |
| ASSUMP-08 | QR-05 12-actuator variant | Shown as QR-05 plus a four-actuator delta. | Other costs of the variant are not priced. | — | Workbook 2026-12-18 |
| ASSUMP-09 | Torque and structure cases | Static torques and masses from the concept paper drafts; DAF 1.5, 2.0 or 3.0 sensitivities; 20×20×2 and 40×40×3 aluminium tube (6082-T6 reference). | Draft values are ESTIMATE / ASSUMED. Actuators named in the drafts are stand-ins, not selections. | — | Workbook 2026-12-18 |
| ASSUMP-10 | DA-03 drive and stability | 16.1 kg, 5° slope, 0.3 m/s² accel, Crr 0.03, wheel radius 0.05 m, track 380 mm, wheelbase 300 mm, μ 0.5. | Analyst assumptions; η 1.0 in the draft and 0.75 here as a sensitivity. | — | Workbook 2026-12-18 |
| ASSUMP-11 | Actuator stand-in listings | RobStride RS00, RS03 and EduLite05 listings from public retail pages seen 2026-12-18, shown as sensitivity only. | Retail listings change and are not quotes. D-003 HOLD: no contact with suppliers. | — | Workbook 2026-12-18 |
