# INTERN-01 submission: BOM and cost tracker (values only; formulas are not kept)

| Property | Value |
|---|---|
| Author | INTERN-01 (Amardeep) |
| Source file | `Amar_Engineering_BOM_Cost_Tracker.xlsx`, dated 2026-12-13, in the owner's Drive |
| Source SHA-256 | `c7706ad94d38edfbb9b38b05c2c9afd6a1b5b6d7e3d8c2284aa91ef622cf5344` |
| Status | PROPOSED; converted automatically, not reviewed |

Paper estimates only. Nothing here is approved, verified or a quotation. The layout may differ from the source. The text below is as submitted, so statements about D-003 reflect the date it was written.

---

### Overview

AMAR — Engineering Feasibility & BOM Cost Workbook

Paper-based engineering screens and editable cost tracker. D-003 HOLD remains active: not a released CAD package, BOM, supplier quotation, procurement approval, or safety validation.

| Concept | Architecture | Baseline actuated DOF / drive | Mass low / nominal / high kg | Concept mass target kg | Historical planning subtotal INR | % of ₹200k study ceiling | Main engineering issue from current paper evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DA-01 | Fixed tabletop dual arm | 6 (plus conditional axis branch) | 4.53 / 6.33 / 8.74 | 5–8 | 112773 | 0.564 | Conditional shoulder-pitch branch and stability depend on actual arm COM; artwork dimensions conflict with full lateral reach interpretation. |
| QR-02 | Standard quadruped | 12 | 5.45 / 6.30 / 17.78 | 4–6 | 166503 | 0.833 | Nominal mass is 0.30 kg above the upper target; 10 Nm anchor does not meet the proposed L-family continuous band. |
| DA-04 | Mobile humanoid dual arm | 8 arm DOF + 2 drive channels | 20.59 / 26.19 / 28.92 | 25–35 | 175051 | 0.875 | 24 V economy case misses 1 kg payload screen; 18 Nm option is 48 V and base/arm COM needs full model. |
| QR-04 | Agile long-leg quadruped | 12 | 6.39 / 7.43 / 18.06 | 5–7 | 170584 | 0.853 | Nominal mass is 0.43 kg above target; upper hip-flexion screen exceeds 10 Nm anchor. |

Important: historical cost totals mirror the repository cost-model snapshot, including optional camera branches where published subtotals included them. DA-04 sums to ₹175,051 on unrounded source inputs versus ₹175,052 in the repo's rounded display (₹1 rounding difference). Prices are not refreshed, are not quotes, and exclude some shipping/customs/voltage-conditioning costs. ₹2,00,000 is a comparison ceiling, not approved spend.

| Workbook sheet | Purpose | Maturity boundary |
| --- | --- | --- |
| BOM Tracker | Category-level cost-input tracker | Not a released or approved BOM |
| Material Estimator | Plate and square-tube mass formulas | Paper geometry assumptions only |
| Torque Sensitivity | Torque and payload sensitivity formulas | Not continuous torque or actuator qualification |
| Structural Screens | Simple beam / tube section screens | Not FEA, design allowable or structural pass |
| Drive & Stability | Slope/rolling resistance and tip-moment sensitivity | Not traction/braking/tip validation |
| Historical Cost Baseline | Repository Week-3 price snapshot | Not current price or quote |
| Inputs & Sources | Assumptions, source dates and gate rules | Review source URLs before use |

### Historical Cost Baseline

Historical Cost Baseline — Reference Only

Transcribed from INTERN-01 Week 3/4 estimate snapshot (revised 2026-12-05; source price snapshot 2026-11-28). Not current vendor quotes, not landed totals, not procurement authorization.

| Concept | Category | Description | Quantity | Unit | Unit price | Currency | FX to INR | Tax % | Input maturity | Source ID | Notes | Extended INR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DA-01 | Actuation | Makiina medium integrated actuator — comparison anchor, not selection | 6 | ea | 90 | USD | 92.914 | 0 | Manufacturer list snapshot; excludes landing costs | S02 | 10 Nm rated; preliminary lab-test language in source. | 50173.5 |
| DA-01 | Compute | Raspberry Pi 5 4 GB board-only MSRP reference | 1 | ea | 110 | USD | 92.914 | 0 | Manufacturer MSRP conversion; excludes kit/import | S15/S16 | Not a complete compute assembly. | 10220.5 |
| DA-01 | Vision | OAK-D Lite camera listing | 1 | ea | 36799 | INR | 1 | 0 | Seller list snapshot; page reports GST included | S14 | Camera/mast scope; optional if owner removes camera. | 36799 |
| DA-01 | Power | 24 V, 10 A, 240 W SMPS listing | 1 | ea | 1732 | INR | 1 | 0 | Seller listing snapshot | S17 | No validated system power design. | 1732 |
| DA-01 | End effector | Light gripper kit | 2 | ea | 489 | INR | 1 | 0 | Seller listing snapshot | S19 | Grip force is not specified. | 978 |
| DA-01 | End effector | MG995 servo for light gripper | 2 | ea | 304.27 | INR | 1 | 0 | Seller listing snapshot; price includes GST | S20 | Hobby/demo servo; not force-qualified. | 608.54 |
| DA-01 | Material | 6061 plate/sheet proxy | 2.7 | kg | 430 | INR | 1 | 0 | Market proxy; not exact grade/shape/quote | S09 | Use for flat stock only; not tube rate. | 1161 |
| DA-01 | Manufacturing allowance | CNC time planning allowance | 6 | h | 600 | INR | 1 | 0 | Analyst hours × medium-low guide rate | S10 | Not a supplier quote or manufacturing instruction. | 3600 |
| DA-01 | Manufacturing allowance | Fabrication/setup allowance | 1 | lot | 3000 | INR | 1 | 0 | Analyst allowance | Estimate | No shop quote. | 3000 |
| DA-01 | Integration allowance | Harness and safety allowance | 1 | lot | 4500 | INR | 1 | 0 | Analyst allowance | Estimate | Not electrical design BOM. | 4500 |
| QR-02 | Actuation | Makiina medium integrated actuator — comparison anchor, not selection | 12 | ea | 90 | USD | 92.914 | 0 | Manufacturer list snapshot; excludes landing costs | S02 | 10 Nm torque screen is not L-family role qualification. | 100347 |
| QR-02 | Energy storage | 8 Ah battery scenario, pro-rated from 10 Ah listing | 0.8 | 10Ah-equivalent | 6899 | INR | 1 | 0 | Analyst pro-rata estimate, not catalog SKU | S11 | 22.2 V nominal; BMS and voltage compatibility require design. | 5519.2 |
| QR-02 | Energy storage | 6S 20 A BMS listing | 1 | ea | 629 | INR | 1 | 0 | Seller listing snapshot | S12 | 20 A rating not validated for robot current. | 629 |
| QR-02 | Compute | Raspberry Pi 5 4 GB board-only MSRP reference | 1 | ea | 110 | USD | 92.914 | 0 | Manufacturer MSRP conversion; excludes kit/import | S15/S16 | Not a complete compute assembly. | 10220.5 |
| QR-02 | Vision | OAK-D Lite camera listing — optional cost branch | 1 | ea | 36799 | INR | 1 | 0 | Seller list snapshot; page reports GST included | S14 | Optional camera price included in published cost case; excluded from baseline mass. | 36799 |
| QR-02 | Material | 6061 plate/sheet proxy | 1.6 | kg | 430 | INR | 1 | 0 | Market proxy; not exact grade/shape/quote | S09 | Use for flat stock only; not tube rate. | 688 |
| QR-02 | Manufacturing allowance | CNC time planning allowance | 8 | h | 600 | INR | 1 | 0 | Analyst hours × medium-low guide rate | S10 | Not a supplier quote or manufacturing instruction. | 4800 |
| QR-02 | Manufacturing allowance | Fabrication/setup allowance | 1 | lot | 3000 | INR | 1 | 0 | Analyst allowance | Estimate | No shop quote. | 3000 |
| QR-02 | Integration allowance | Harness and safety allowance | 1 | lot | 4500 | INR | 1 | 0 | Analyst allowance | Estimate | Not electrical design BOM. | 4500 |
| DA-04 | Actuation | Makiina medium integrated actuator — 24 V economy comparison | 8 | ea | 90 | USD | 92.914 | 0 | Manufacturer list snapshot; excludes landing costs | S02 | Fails 1 kg payload shoulder-pitch screen; not selected. | 66898 |
| DA-04 | Drive | 24 V 100 W motor + dual-driver listing | 2 | ea | 11664 | INR | 1 | 0.18 | Seller listing ex-GST plus 18% tax sensitivity | S18 | Listing title says 25 rpm; description elsewhere says 35 rpm; two combos conservatively counted. | 27527 |
| DA-04 | Energy storage | 22.2 V 10 Ah pack listing | 1 | ea | 6899 | INR | 1 | 0 | Seller listing snapshot | S11 | No BMS included; direct 24 V compatibility not assumed. | 6899 |
| DA-04 | Energy storage | 6S 20 A BMS listing | 1 | ea | 629 | INR | 1 | 0 | Seller listing snapshot | S12 | 20 A rating not validated for robot current. | 629 |
| DA-04 | Compute | Raspberry Pi 5 4 GB board-only MSRP reference | 1 | ea | 110 | USD | 92.914 | 0 | Manufacturer MSRP conversion; excludes kit/import | S15/S16 | Not a complete compute assembly. | 10220.5 |
| DA-04 | Vision | OAK-D Lite camera listing | 1 | ea | 36799 | INR | 1 | 0 | Seller list snapshot; page reports GST included | S14 | Camera/mast scope. | 36799 |
| DA-04 | End effector | Light gripper kit | 2 | ea | 489 | INR | 1 | 0 | Seller listing snapshot | S19 | Grip force is not specified. | 978 |
| DA-04 | End effector | MG995 servo for light gripper | 2 | ea | 304.27 | INR | 1 | 0 | Seller listing snapshot; price includes GST | S20 | Hobby/demo servo; not force-qualified. | 608.54 |
| DA-04 | Material | 6061 plate/sheet proxy | 11.61 | kg | 430 | INR | 1 | 0 | Market proxy; not exact grade/shape/quote | S09 | Use for flat stock only; not tube rate. | 4992.3 |
| DA-04 | Manufacturing allowance | CNC time planning allowance | 20 | h | 600 | INR | 1 | 0 | Analyst hours × medium-low guide rate | S10 | Not a supplier quote or manufacturing instruction. | 12000 |
| DA-04 | Manufacturing allowance | Fabrication/setup allowance | 1 | lot | 3000 | INR | 1 | 0 | Analyst allowance | Estimate | No shop quote. | 3000 |
| DA-04 | Integration allowance | Harness and safety allowance | 1 | lot | 4500 | INR | 1 | 0 | Analyst allowance | Estimate | Not electrical design BOM. | 4500 |
| QR-04 | Actuation | Makiina medium integrated actuator — comparison anchor, not selection | 12 | ea | 90 | USD | 92.914 | 0 | Manufacturer list snapshot; excludes landing costs | S02 | 10 Nm does not clear upper hip-flexion screen. | 100347 |
| QR-04 | Energy storage | 22.2 V 10 Ah pack listing | 1 | ea | 6899 | INR | 1 | 0 | Seller listing snapshot | S11 | No BMS included; direct 24 V compatibility not assumed. | 6899 |
| QR-04 | Energy storage | 6S 20 A BMS listing | 1 | ea | 629 | INR | 1 | 0 | Seller listing snapshot | S12 | 20 A rating not validated for robot current. | 629 |
| QR-04 | Compute | Raspberry Pi 5 4 GB board-only MSRP reference | 1 | ea | 110 | USD | 92.914 | 0 | Manufacturer MSRP conversion; excludes kit/import | S15/S16 | Not a complete compute assembly. | 10220.5 |
| QR-04 | Vision | OAK-D Lite camera listing — optional cost branch | 1 | ea | 36799 | INR | 1 | 0 | Seller list snapshot; page reports GST included | S14 | Optional camera price included in cost case; excluded from baseline mass. | 36799 |
| QR-04 | Material | 6061 plate/sheet proxy | 2.3 | kg | 430 | INR | 1 | 0 | Market proxy; not exact grade/shape/quote | S09 | Use for flat stock only; not tube rate. | 989 |
| QR-04 | Manufacturing allowance | CNC time planning allowance | 12 | h | 600 | INR | 1 | 0 | Analyst hours × medium-low guide rate | S10 | Not a supplier quote or manufacturing instruction. | 7200 |
| QR-04 | Manufacturing allowance | Fabrication/setup allowance | 1 | lot | 3000 | INR | 1 | 0 | Analyst allowance | Estimate | No shop quote. | 3000 |
| QR-04 | Integration allowance | Harness and safety allowance | 1 | lot | 4500 | INR | 1 | 0 | Analyst allowance | Estimate | Not electrical design BOM. | 4500 |

### BOM Tracker

BOM & Price Tracker — Editable Working Template

Estimate-only category register. Historical reference prices are carried over as starting points; supplier, part number, current price, quote date and approval are intentionally blank. Do not use for procurement under D-003 HOLD.

| Concept | Reference subtotal (INR) | Tracker subtotal (INR) | Pricing status |  | Yellow cells are editable. Historical values are indicative only; blank categories are genuinely TBD, not zero-cost. Replace reference values only with documented evidence after the programme gate allows it. |
| --- | --- | --- | --- | --- | --- |
| DA-01 | 112773 | 112773 | Estimate baseline / update only after owner gate |  |  |
| QR-02 | 166503 | 166503 | Estimate baseline / update only after owner gate |  |  |
| DA-04 | 175051 | 175051 | Estimate baseline / update only after owner gate |  |  |
| QR-04 | 170584 | 170584 | Estimate baseline / update only after owner gate |  |  |

| Concept | Temp category ID | Category | Description / requirement placeholder | Qty | Unit | Reference unit price / edit | Currency | FX to INR | Tax % | Freight INR | Other INR | Extended ex-tax INR | Landed estimate INR | Supplier / vendor | Source or quote URL | Price / quote date | Status | Notes / limitations |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DA-01 | TMP-001 | Actuation | Makiina medium integrated actuator — comparison anchor, not selection | 6 | ea | 90 | USD | 92.914 | 0 |  |  | 50173.5 | 50173.5 |  | https://makiina.com/actuator | 2026-11-28 | Historical estimate | Manufacturer list snapshot; excludes landing costs. Source ID S02. 10 Nm rated; preliminary lab-test language in source. |
| DA-01 | TMP-002 | Compute | Raspberry Pi 5 4 GB board-only MSRP reference | 1 | ea | 110 | USD | 92.914 | 0 |  |  | 10220.5 | 10220.5 |  | https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008348-DS-10-raspberry-pi-5-product-brief.pdf | 2026-11-28 | Historical estimate | Manufacturer MSRP conversion; excludes kit/import. Source ID S15/S16. Not a complete compute assembly. |
| DA-01 | TMP-003 | Vision | OAK-D Lite camera listing | 1 | ea | 36799 | INR | 1 | 0 |  |  | 36799 | 36799 |  | https://robu.in/product/luxonis-oak-d-lite-robotics-camera-with-auto-focus | 2026-11-28 | Historical estimate | Seller list snapshot; page reports GST included. Source ID S14. Camera/mast scope; optional if owner removes camera. |
| DA-01 | TMP-004 | Power | 24 V, 10 A, 240 W SMPS listing | 1 | ea | 1732 | INR | 1 | 0 |  |  | 1732 | 1732 |  | https://www.flyrobo.in/24v-10a-smps-industrial-power-supply | 2026-11-28 | Historical estimate | Seller listing snapshot. Source ID S17. No validated system power design. |
| DA-01 | TMP-005 | End effector | Light gripper kit | 2 | ea | 489 | INR | 1 | 0 |  |  | 978 | 978 |  | https://robu.in/product/easymech-mg995-robot-gripper-for-robotic-arm/ | 2026-11-28 | Historical estimate | Seller listing snapshot. Source ID S19. Grip force is not specified. |
| DA-01 | TMP-006 | End effector | MG995 servo for light gripper | 2 | ea | 304.27 | INR | 1 | 0 |  |  | 608.54 | 608.54 |  | https://roboticsdna.in/product/mg995r-180-deg-servo-motor | 2026-11-28 | Historical estimate | Seller listing snapshot; price includes GST. Source ID S20. Hobby/demo servo; not force-qualified. |
| DA-01 | TMP-007 | Material | 6061 plate/sheet proxy | 2.7 | kg | 430 | INR | 1 | 0 |  |  | 1161 | 1161 |  | https://sachiyasteel.com/blog/aluminium-6061-price-list-per-kg-india-usa/ | 2026-11-28 | Historical estimate | Market proxy; not exact grade/shape/quote. Source ID S09. Use for flat stock only; not tube rate. |
| DA-01 | TMP-008 | Manufacturing allowance | CNC time planning allowance | 6 | h | 600 | INR | 1 | 0 |  |  | 3600 | 3600 |  | https://brrightsun.com/2026/11/13/cnc-machining-cost-per-hour-india/ | 2026-11-28 | Historical estimate | Analyst hours × medium-low guide rate. Source ID S10. Not a supplier quote or manufacturing instruction. |
| DA-01 | TMP-009 | Manufacturing allowance | Fabrication/setup allowance | 1 | lot | 3000 | INR | 1 | 0 |  |  | 3000 | 3000 |  |  | 2026-11-28 | Historical estimate | Analyst allowance. Source ID Estimate. No shop quote. |
| DA-01 | TMP-010 | Integration allowance | Harness and safety allowance | 1 | lot | 4500 | INR | 1 | 0 |  |  | 4500 | 4500 |  |  | 2026-11-28 | Historical estimate | Analyst allowance. Source ID Estimate. Not electrical design BOM. |
| QR-02 | TMP-011 | Actuation | Makiina medium integrated actuator — comparison anchor, not selection | 12 | ea | 90 | USD | 92.914 | 0 |  |  | 100347 | 100347 |  | https://makiina.com/actuator | 2026-11-28 | Historical estimate | Manufacturer list snapshot; excludes landing costs. Source ID S02. 10 Nm torque screen is not L-family role qualification. |
| QR-02 | TMP-012 | Energy storage | 8 Ah battery scenario, pro-rated from 10 Ah listing | 0.8 | 10Ah-equivalent | 6899 | INR | 1 | 0 |  |  | 5519.2 | 5519.2 |  | https://robu.in/product/li-ion-24v-10ah-6s3p-ebike-battery-pack-no-bms/ | 2026-11-28 | Historical estimate | Analyst pro-rata estimate, not catalog SKU. Source ID S11. 22.2 V nominal; BMS and voltage compatibility require design. |
| QR-02 | TMP-013 | Energy storage | 6S 20 A BMS listing | 1 | ea | 629 | INR | 1 | 0 |  |  | 629 | 629 |  | https://robu.in/product/tdt-li-ion-nmc-6s-22-2v-20a/ | 2026-11-28 | Historical estimate | Seller listing snapshot. Source ID S12. 20 A rating not validated for robot current. |
| QR-02 | TMP-014 | Compute | Raspberry Pi 5 4 GB board-only MSRP reference | 1 | ea | 110 | USD | 92.914 | 0 |  |  | 10220.5 | 10220.5 |  | https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008348-DS-10-raspberry-pi-5-product-brief.pdf | 2026-11-28 | Historical estimate | Manufacturer MSRP conversion; excludes kit/import. Source ID S15/S16. Not a complete compute assembly. |
| QR-02 | TMP-015 | Vision | OAK-D Lite camera listing — optional cost branch | 1 | ea | 36799 | INR | 1 | 0 |  |  | 36799 | 36799 |  | https://robu.in/product/luxonis-oak-d-lite-robotics-camera-with-auto-focus | 2026-11-28 | Historical estimate | Seller list snapshot; page reports GST included. Source ID S14. Optional camera price included in published cost case; excluded from baseline mass. |
| QR-02 | TMP-016 | Material | 6061 plate/sheet proxy | 1.6 | kg | 430 | INR | 1 | 0 |  |  | 688 | 688 |  | https://sachiyasteel.com/blog/aluminium-6061-price-list-per-kg-india-usa/ | 2026-11-28 | Historical estimate | Market proxy; not exact grade/shape/quote. Source ID S09. Use for flat stock only; not tube rate. |
| QR-02 | TMP-017 | Manufacturing allowance | CNC time planning allowance | 8 | h | 600 | INR | 1 | 0 |  |  | 4800 | 4800 |  | https://brrightsun.com/2026/11/13/cnc-machining-cost-per-hour-india/ | 2026-11-28 | Historical estimate | Analyst hours × medium-low guide rate. Source ID S10. Not a supplier quote or manufacturing instruction. |
| QR-02 | TMP-018 | Manufacturing allowance | Fabrication/setup allowance | 1 | lot | 3000 | INR | 1 | 0 |  |  | 3000 | 3000 |  |  | 2026-11-28 | Historical estimate | Analyst allowance. Source ID Estimate. No shop quote. |
| QR-02 | TMP-019 | Integration allowance | Harness and safety allowance | 1 | lot | 4500 | INR | 1 | 0 |  |  | 4500 | 4500 |  |  | 2026-11-28 | Historical estimate | Analyst allowance. Source ID Estimate. Not electrical design BOM. |
| DA-04 | TMP-020 | Actuation | Makiina medium integrated actuator — 24 V economy comparison | 8 | ea | 90 | USD | 92.914 | 0 |  |  | 66898 | 66898 |  | https://makiina.com/actuator | 2026-11-28 | Historical estimate | Manufacturer list snapshot; excludes landing costs. Source ID S02. Fails 1 kg payload shoulder-pitch screen; not selected. |
| DA-04 | TMP-021 | Drive | 24 V 100 W motor + dual-driver listing | 2 | ea | 11664 | INR | 1 | 0.18 |  |  | 23328 | 27527 |  | https://robokits.co.in/solar-panel-cleaning-robot-parts/motor-and-driver-combo/rhino-24v-25rpm-100w-ig52-dc-motor-with-rhino-mdd20amp-dual-driver-2-channels | 2026-11-28 | Historical estimate | Seller listing ex-GST plus 18% tax sensitivity. Source ID S18. Listing title says 25 rpm; description elsewhere says 35 rpm; two combos conservatively counted. |
| DA-04 | TMP-022 | Energy storage | 22.2 V 10 Ah pack listing | 1 | ea | 6899 | INR | 1 | 0 |  |  | 6899 | 6899 |  | https://robu.in/product/li-ion-24v-10ah-6s3p-ebike-battery-pack-no-bms/ | 2026-11-28 | Historical estimate | Seller listing snapshot. Source ID S11. No BMS included; direct 24 V compatibility not assumed. |
| DA-04 | TMP-023 | Energy storage | 6S 20 A BMS listing | 1 | ea | 629 | INR | 1 | 0 |  |  | 629 | 629 |  | https://robu.in/product/tdt-li-ion-nmc-6s-22-2v-20a/ | 2026-11-28 | Historical estimate | Seller listing snapshot. Source ID S12. 20 A rating not validated for robot current. |
| DA-04 | TMP-024 | Compute | Raspberry Pi 5 4 GB board-only MSRP reference | 1 | ea | 110 | USD | 92.914 | 0 |  |  | 10220.5 | 10220.5 |  | https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008348-DS-10-raspberry-pi-5-product-brief.pdf | 2026-11-28 | Historical estimate | Manufacturer MSRP conversion; excludes kit/import. Source ID S15/S16. Not a complete compute assembly. |
| DA-04 | TMP-025 | Vision | OAK-D Lite camera listing | 1 | ea | 36799 | INR | 1 | 0 |  |  | 36799 | 36799 |  | https://robu.in/product/luxonis-oak-d-lite-robotics-camera-with-auto-focus | 2026-11-28 | Historical estimate | Seller list snapshot; page reports GST included. Source ID S14. Camera/mast scope. |
| DA-04 | TMP-026 | End effector | Light gripper kit | 2 | ea | 489 | INR | 1 | 0 |  |  | 978 | 978 |  | https://robu.in/product/easymech-mg995-robot-gripper-for-robotic-arm/ | 2026-11-28 | Historical estimate | Seller listing snapshot. Source ID S19. Grip force is not specified. |
| DA-04 | TMP-027 | End effector | MG995 servo for light gripper | 2 | ea | 304.27 | INR | 1 | 0 |  |  | 608.54 | 608.54 |  | https://roboticsdna.in/product/mg995r-180-deg-servo-motor | 2026-11-28 | Historical estimate | Seller listing snapshot; price includes GST. Source ID S20. Hobby/demo servo; not force-qualified. |
| DA-04 | TMP-028 | Material | 6061 plate/sheet proxy | 11.61 | kg | 430 | INR | 1 | 0 |  |  | 4992.3 | 4992.3 |  | https://sachiyasteel.com/blog/aluminium-6061-price-list-per-kg-india-usa/ | 2026-11-28 | Historical estimate | Market proxy; not exact grade/shape/quote. Source ID S09. Use for flat stock only; not tube rate. |
| DA-04 | TMP-029 | Manufacturing allowance | CNC time planning allowance | 20 | h | 600 | INR | 1 | 0 |  |  | 12000 | 12000 |  | https://brrightsun.com/2026/11/13/cnc-machining-cost-per-hour-india/ | 2026-11-28 | Historical estimate | Analyst hours × medium-low guide rate. Source ID S10. Not a supplier quote or manufacturing instruction. |
| DA-04 | TMP-030 | Manufacturing allowance | Fabrication/setup allowance | 1 | lot | 3000 | INR | 1 | 0 |  |  | 3000 | 3000 |  |  | 2026-11-28 | Historical estimate | Analyst allowance. Source ID Estimate. No shop quote. |
| DA-04 | TMP-031 | Integration allowance | Harness and safety allowance | 1 | lot | 4500 | INR | 1 | 0 |  |  | 4500 | 4500 |  |  | 2026-11-28 | Historical estimate | Analyst allowance. Source ID Estimate. Not electrical design BOM. |
| QR-04 | TMP-032 | Actuation | Makiina medium integrated actuator — comparison anchor, not selection | 12 | ea | 90 | USD | 92.914 | 0 |  |  | 100347 | 100347 |  | https://makiina.com/actuator | 2026-11-28 | Historical estimate | Manufacturer list snapshot; excludes landing costs. Source ID S02. 10 Nm does not clear upper hip-flexion screen. |
| QR-04 | TMP-033 | Energy storage | 22.2 V 10 Ah pack listing | 1 | ea | 6899 | INR | 1 | 0 |  |  | 6899 | 6899 |  | https://robu.in/product/li-ion-24v-10ah-6s3p-ebike-battery-pack-no-bms/ | 2026-11-28 | Historical estimate | Seller listing snapshot. Source ID S11. No BMS included; direct 24 V compatibility not assumed. |
| QR-04 | TMP-034 | Energy storage | 6S 20 A BMS listing | 1 | ea | 629 | INR | 1 | 0 |  |  | 629 | 629 |  | https://robu.in/product/tdt-li-ion-nmc-6s-22-2v-20a/ | 2026-11-28 | Historical estimate | Seller listing snapshot. Source ID S12. 20 A rating not validated for robot current. |
| QR-04 | TMP-035 | Compute | Raspberry Pi 5 4 GB board-only MSRP reference | 1 | ea | 110 | USD | 92.914 | 0 |  |  | 10220.5 | 10220.5 |  | https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008348-DS-10-raspberry-pi-5-product-brief.pdf | 2026-11-28 | Historical estimate | Manufacturer MSRP conversion; excludes kit/import. Source ID S15/S16. Not a complete compute assembly. |
| QR-04 | TMP-036 | Vision | OAK-D Lite camera listing — optional cost branch | 1 | ea | 36799 | INR | 1 | 0 |  |  | 36799 | 36799 |  | https://robu.in/product/luxonis-oak-d-lite-robotics-camera-with-auto-focus | 2026-11-28 | Historical estimate | Seller list snapshot; page reports GST included. Source ID S14. Optional camera price included in cost case; excluded from baseline mass. |
| QR-04 | TMP-037 | Material | 6061 plate/sheet proxy | 2.3 | kg | 430 | INR | 1 | 0 |  |  | 989 | 989 |  | https://sachiyasteel.com/blog/aluminium-6061-price-list-per-kg-india-usa/ | 2026-11-28 | Historical estimate | Market proxy; not exact grade/shape/quote. Source ID S09. Use for flat stock only; not tube rate. |
| QR-04 | TMP-038 | Manufacturing allowance | CNC time planning allowance | 12 | h | 600 | INR | 1 | 0 |  |  | 7200 | 7200 |  | https://brrightsun.com/2026/11/13/cnc-machining-cost-per-hour-india/ | 2026-11-28 | Historical estimate | Analyst hours × medium-low guide rate. Source ID S10. Not a supplier quote or manufacturing instruction. |
| QR-04 | TMP-039 | Manufacturing allowance | Fabrication/setup allowance | 1 | lot | 3000 | INR | 1 | 0 |  |  | 3000 | 3000 |  |  | 2026-11-28 | Historical estimate | Analyst allowance. Source ID Estimate. No shop quote. |
| QR-04 | TMP-040 | Integration allowance | Harness and safety allowance | 1 | lot | 4500 | INR | 1 | 0 |  |  | 4500 | 4500 |  |  | 2026-11-28 | Historical estimate | Analyst allowance. Source ID Estimate. Not electrical design BOM. |
| DA-01 | TMP-041 | Flat stock | Plate / base, secondary gussets and covers; exact thickness & grade TBD |  | kg |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| DA-01 | TMP-042 | Extrusion / tube | Arm links and structural tube; profile, alloy and length TBD |  | m |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| DA-01 | TMP-043 | Machined interfaces | Shoulder, elbow, wrist and gripper interface parts; drawing TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| DA-01 | TMP-044 | Bearings / bushings | Joint support and bearing sets; sizes/load ratings TBD |  | set |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| DA-01 | TMP-045 | Fasteners | Metric fastener assortment; grades and quantities TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| DA-01 | TMP-046 | Power protection | Fuse, disconnect, E-stop and protection devices; ratings TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| DA-01 | TMP-047 | Cable / connectors | Power and signal harness; length and connector series TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-02 | TMP-048 | Flat stock | Body / hip plates and foot plates; exact grade and thickness TBD |  | kg |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-02 | TMP-049 | Extrusion / tube | Upper/lower leg links and body rails; section and length TBD |  | m |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-02 | TMP-050 | Machined interfaces | Hip and knee brackets / adapters; drawings TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-02 | TMP-051 | Bearings / bushings | 12 joint bearing/support sets; sizes TBD |  | set |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-02 | TMP-052 | Fasteners | Joint and chassis fastener set; specification TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-02 | TMP-053 | Foot pads | Ground-contact material and geometry TBD |  | set |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-02 | TMP-054 | Power protection | Fuse, disconnect, E-stop and protection devices; ratings TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-02 | TMP-055 | Cable / connectors | Moving-leg harness and strain relief; route TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-02 | TMP-056 | Thermal / cooling | Actuator and compute thermal provisions; loads TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| DA-04 | TMP-057 | Flat stock | Base, torso, mounting and cover plate stock; grade/thickness TBD |  | kg |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| DA-04 | TMP-058 | Extrusion / tube | Chassis rails and arm links; section and length TBD |  | m |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| DA-04 | TMP-059 | Machined interfaces | Shoulder, torso, wheel and arm mount interfaces; drawings TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| DA-04 | TMP-060 | Bearings / bushings | Arm and drive support bearings; sizes TBD |  | set |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| DA-04 | TMP-061 | Fasteners | Chassis / arm / wheel fasteners; specification TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| DA-04 | TMP-062 | Wheels / tyres | Driven and caster/support wheels; diameter and traction TBD |  | set |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| DA-04 | TMP-063 | Drive couplings | Hub, coupling and brake elements; interface TBD |  | set |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| DA-04 | TMP-064 | Power protection | Main fuse, contactor, E-stop and distribution; ratings TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| DA-04 | TMP-065 | Cable / connectors | Articulated arm and mobile-base harness; lengths TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| DA-04 | TMP-066 | Cooling / enclosure | Compute enclosure and thermal management; dimensions TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-04 | TMP-067 | Flat stock | Body, hip, foot and sensor plates; grade/thickness TBD |  | kg |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-04 | TMP-068 | Extrusion / tube | Long-leg links and body rails; section and length TBD |  | m |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-04 | TMP-069 | Machined interfaces | Hip, knee and foot adapters; cross-section/layout TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-04 | TMP-070 | Bearings / bushings | 12 joint bearing/support sets; load ratings TBD |  | set |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-04 | TMP-071 | Fasteners | Chassis, joint and foot fasteners; grade TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-04 | TMP-072 | Foot pads | Ground-contact material and geometry TBD |  | set |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-04 | TMP-073 | Power protection | Fuse, disconnect, E-stop and protection devices; ratings TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-04 | TMP-074 | Cable / connectors | Long-leg moving harness and strain relief; route TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-04 | TMP-075 | Sensor mount | Optional adjustable sensor module; scope TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |
| QR-04 | TMP-076 | Cooling / enclosure | Compute and power enclosure / thermal management TBD |  | lot |  | INR | 1 |  |  |  |  |  |  |  |  | Not priced / TBD | Category placeholder only; do not infer zero cost or select parts. |

### Material Estimator

Material Mass & Cost Estimator

Geometry-only takeoff formulas for selected paper scenarios. Plate stock proxy is INR 430/kg (historical estimate); no tube/extrusion rate is assumed. Dimensions are analyst inputs, not approved drawings or material selections.

| Concept | Item / scenario | Shape | Qty | Length mm | Width / OD mm | Thickness / wall mm | Density kg/m³ | Rate INR/kg | Calculated mass kg | Estimated material cost INR | Evidence / assumptions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DA-01 | Base plate 300×250×4 (concept target footprint) | PLATE | 1 | 300 | 250 | 4 | 2700 | 430 | 0.81 | 348.3 | Area takeoff only; thickness is a paper assumption. 6061 plate proxy; strength not assessed. |
| DA-01 | Two 350 mm arm tube runs, 20×20×2 | SQUARE_TUBE | 1 | 700 | 20 | 2 | 2700 |  | 0.272 |  | Total length = 2×350 mm. Tube price deliberately blank; plate rate not transferable. |
| QR-02 | Two body panels 350×260×1.5 | PLATE | 2 | 350 | 260 | 1.5 | 2700 | 430 | 0.737 | 316.953 | Panel thickness is a paper assumption, not design release. |
| QR-02 | Leg tube total length 880 mm, 20×20×2 | SQUARE_TUBE | 1 | 880 | 20 | 2 | 2700 |  | 0.342 |  | Total length from paper mass budget; tube rate blank. |
| DA-04 | Base plate 500×600×4 | PLATE | 1 | 500 | 600 | 4 | 2700 | 430 | 3.24 | 1393.2 | Thickness is an analyst input; no plate stress/deflection validation. |
| DA-04 | Rails total 3.40 m, 40×40×3 | SQUARE_TUBE | 1 | 3400 | 40 | 3 | 2700 |  | 4.076 |  | Tube price blank. Rails/joins not verified. |
| DA-04 | Two torso panels 400×600×1.5 | PLATE | 2 | 400 | 600 | 1.5 | 2700 | 430 | 1.944 | 835.92 | Panel area/mass proxy only. |
| DA-04 | Arm tube total length 900 mm, 20×20×2 | SQUARE_TUBE | 1 | 900 | 20 | 2 | 2700 |  | 0.35 |  | Tube price blank; paper scenario. |
| QR-04 | Two body panels 450×280×2 | PLATE | 2 | 450 | 280 | 2 | 2700 | 430 | 1.361 | 585.144 | Thickness assumption only. |
| QR-04 | Long leg tube total length 1120 mm, 20×20×2 | SQUARE_TUBE | 1 | 1120 | 20 | 2 | 2700 |  | 0.435 |  | Tube price blank; paper scenario. |

| Concept | Plate+Tube mass kg | Material cost INR | Note |
| --- | --- | --- | --- |
| DA-01 | 1.082 | 348.3 | Tube rate missing; partial priced cost only. |
| QR-02 | 1.079 | 316.953 | Tube rate missing; partial priced cost only. |
| DA-04 | 9.61 | 2229.12 | Tube rate missing; partial priced cost only. |
| QR-04 | 1.796 | 585.144 | Tube rate missing; partial priced cost only. |

### Torque Sensitivity

Joint Torque Sensitivity Screens

Formula-driven paper screens. DAF / headroom multipliers are sensitivities, not certified safety factors. Human joint-axis, pose, payload and continuous-duty requirements remain to be confirmed.

| Concept | Joint / scenario | Robot or scenario mass kg | Payload kg | Perp. lever arm mm | Gravity torque input Nm | Inertia kg·m² | Angular accel rad/s² | DAF / headroom | Static torque Nm | Inertial torque Nm | Screen torque Nm | Interpretation / limits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DA-01 | Shoulder pitch — conditional branch |  |  |  | 2.494 | 0.068 | 10 | 1.5 | 2.494 | 0.683 | 4.766 | Source point-mass screen; extra pitch DOF is a conditional branch, not baseline axis count. |
| DA-01 | Shoulder yaw — vertical-axis idealisation |  |  |  | 0 | 0.068 | 10 | 1.5 | 0 | 0.683 | 1.025 | Gravity idealised as zero about vertical axis; inertial screen only. |
| DA-01 | Elbow pitch |  |  |  | 0.78 | 0.011 | 10 | 1.5 | 0.78 | 0.109 | 1.334 | Point-mass screen; distributed link inertia omitted. |
| DA-01 | Wrist pitch alternative |  |  |  | 0.19 | 0.001 | 10 | 1.5 | 0.19 | 0.013 | 0.305 | Pitch/rotation alternatives need owner axis clarification. |
| DA-04 | Shoulder pitch — 0.5 kg payload |  | 0.5 |  | 4.7 | 0.184 | 10 | 1.5 | 4.7 | 1.843 | 9.815 | 450 mm reach source scenario; point masses; acceleration 10 rad/s² is assumed. |
| DA-04 | Shoulder pitch — 1.0 kg payload |  | 1 |  | 6.9 | 0.286 | 10 | 1.5 | 6.9 | 2.856 | 14.634 | Largest arm planning case in source calculation; no thermal/continuous inference. |
| DA-04 | Elbow pitch — 1.0 kg payload |  | 1 |  | 2.93 | 0.062 | 10 | 1.5 | 2.93 | 0.621 | 5.326 | Source calculation point-mass branch. |
| DA-04 | Wrist pitch — 1.0 kg payload |  | 1 |  | 0.79 | 0.006 | 10 | 1.5 | 0.79 | 0.059 | 1.273 | Source calculation point-mass branch. |
| QR-02 | Hip flexion — nominal 6.30 kg, DAF 1.5 | 6.3 | 0 | 90 |  |  | 0 | 1.5 | 5.562 | 0 | 8.343 | All robot weight assigned to one leg; conservative static load-sharing screen, not gait. |
| QR-02 | Hip flexion — +1 kg payload, DAF 1.5 | 6.3 | 1 | 90 |  |  | 0 | 1.5 | 6.445 | 0 | 9.668 | Robot mass plus payload; single-leg full-weight assumption. |
| QR-02 | Hip flexion — +1 kg payload, DAF 2.0 | 6.3 | 1 | 90 |  |  | 0 | 2 | 6.445 | 0 | 12.89 | Sensitivity only; DAF 2.0 not a validated impact factor. |
| QR-04 | Hip flexion — nominal 7.43 kg, DAF 1.5 | 7.43 | 0 | 103.4 |  |  | 0 | 1.5 | 7.537 | 0 | 11.305 | All robot weight assigned to one leg; representative long-leg pose. |
| QR-04 | Hip flexion — +1 kg payload, DAF 1.5 | 7.43 | 1 | 103.4 |  |  | 0 | 1.5 | 8.551 | 0 | 12.827 | Robot mass plus payload; single-leg full-weight assumption. |
| QR-04 | Hip flexion — +1 kg payload, DAF 2.0 | 7.43 | 1 | 103.4 |  |  | 0 | 2 | 8.551 | 0 | 17.102 | Sensitivity only; DAF 2.0 not a validated impact factor. |

### Structural Screens

Conditional Structural Member Screens

Idealised beam / section calculations only. 6082-T6 properties are a conditional data-sheet reference, not a material selection or design allowable; geometry, temper, joint details and load paths need engineering confirmation.

| Section reference | Outer b mm | Wall t mm | Area mm² | Second moment I mm⁴ | Section modulus Z mm³ |  | Conditional material property | Value |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20×20×2 square tube | 20 | 2 | 144 | 7872 | 787.2 |  | Density kg/m³ | 2700 |
| 40×40×3 square tube | 40 | 3 | 444 | 101972 | 5098.6 |  | Young's modulus MPa | 70000 |
|  |  |  |  |  |  |  | 0.2% proof stress MPa | 310 |
|  |  |  |  |  |  |  | Source: thyssenkrupp 6082 datasheet; verify product form, temper and certification before use. |  |

| Concept | Idealisation | Section reference | Mass kg | Input torque Nm | Span / length mm | Rails / load paths | DAF | Static moment Nm | Moment incl. DAF Nm | Bending stress MPa | Deflection mm | Stress / 310 MPa (reference only) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DA-01 | Cantilever point mass | 20×20×2 | 0.56 |  | 175 | 1 | 1.5 | 0.961 | 1.442 | 1.832 | 0.027 | 0.006 |
| DA-04 | Cantilever point mass | 20×20×2 | 1.387 |  | 225 | 1 | 1.5 | 3.061 | 4.592 | 5.834 | 0.141 | 0.019 |
| QR-02 | Joint torque input | 20×20×2 |  | 9.668 | 220 | 1 | 1 | 9.668 | 9.668 | 12.281 |  | 0.04 |
| QR-04 | Joint torque input | 20×20×2 |  | 12.826 | 280 | 1 | 1 | 12.826 | 12.826 | 16.294 |  | 0.053 |
| DA-04 | Two-rail simply-supported UDL | 40×40×3 | 30 |  | 600 | 2 | 2 | 11.036 | 22.073 | 4.329 | 0.116 | 0.014 |

Interpretation: calculated stress and deflection refer only to idealised member models. Ratios to a typical proof stress are not safety factors. Excluded: local buckling, section orientation/weak-axis effects, holes, joints, bolts, welds, fatigue, impact, torsion, stress concentrations, manufacturing tolerances, corrosion, load sharing and dynamic resonance. Do not infer a structural pass from low nominal beam stress.

### Drive & Stability

Drive, Support Load & Tip-Moment Sensitivity

Sensitivity calculations, not performance or safety validation. Rolling resistance, drivetrain efficiency, slope, acceleration and DAF are analyst assumptions; actual wheel loading, braking, traction and robot COM remain unknown.

| Robot mass kg | Slope deg | Accel m/s² | Crr | Wheel radius m | Drivetrain efficiency | Drive DAF | Gravity m/s² | Torque per side Nm incl. DAF | Wheel speed rpm | Linear speed m/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 25 | 5 | 0.5 | 0.05 | 0.05 | 0.75 | 1.5 | 9.81 | 2.305 | 25 | 0.131 |
| 30 | 5 | 0.5 | 0.05 | 0.05 | 0.75 | 1.5 | 9.81 | 2.765 | 25 | 0.131 |
| 35 | 5 | 0.5 | 0.05 | 0.05 | 0.75 | 1.5 | 9.81 | 3.226 | 25 | 0.131 |

| Robot mass kg | Wheelbase mm | COM offset from center mm | g m/s² | Arm shoulder moment, both arms Nm | Restoring moment Nm | Arm/restoring ratio | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 30 | 600 | 0 | 9.81 | 13.8 | 88.29 | 0.156 | Simplified side-edge tip moment; robot COM represented by a point mass at given offset. |
| 30 | 600 | 50 | 9.81 | 13.8 | 73.575 | 0.188 | 50 mm forward COM shift sensitivity. |
| 30 | 600 | 100 | 9.81 | 13.8 | 58.86 | 0.234 | 100 mm forward COM shift sensitivity. |

| Concept | Estimated mass kg | Payload kg | Total weight N | Equal 4-foot load N/foot | Conservative one-leg load N |
| --- | --- | --- | --- | --- | --- |
| QR-02 | 6.3 | 1 | 71.613 | 17.903 | 71.613 |
| QR-04 | 7.43 | 1 | 82.698 | 20.675 | 82.698 |

Drive torque formula: τ/side = m[g·sin(θ) + a + Crr·g·cos(θ)]·r /(2η) × DAF. At 35 kg, 5°, 0.5 m/s², Crr=0.05, η=0.75, r=50 mm and DAF=1.5, the estimate is about 3.23 Nm/side; prior screen of 1.78 Nm/side omitted rolling resistance and efficiency loss. Stability rows compare shoulder moment with idealized restoring moment only; arm mass/COM shifts, dynamic acceleration, uneven floor and support geometry are omitted.

### Inputs & Sources

Inputs, Assumptions & Source Register

Workbook generated 2026-12-13. Repository source files define the governing scope. Historical pricing is carried forward for comparison only and is not live-verified.

| ID | Source / assumption | Value / treatment used | Maturity / limitation | Reference URL | Access / snapshot date |
| --- | --- | --- | --- | --- | --- |
| GOV-01 | Kritva mechanical CAD workflow policy | D-003 HOLD remains active for robot-level CAD, CAD-derived mass, FEA, component selection, final BOM, quotes, procurement, fabrication, prototype and design freeze. | Governing repo policy; owner decision required to change scope. | https://github.com/KritvaOS/kritva-mechanical/blob/main/docs/CAD_WORKFLOW.md | Checked 2026-12-13 |
| GOV-02 | Kritva program decision log | D-003 Accepted; D-052 only releases actuator workstreams; D-202 confirms D-003 stays active for robot CAD/BOM/quotes/procurement/fabrication. | Programme decision record overrides informal interpretation. | https://github.com/KritvaOS/kritva-program/blob/main/v2/DECISIONS.md | Checked 2026-12-13 |
| GOV-03 | Intern assignments / feasibility scope | INTERN-01 owns DA-01, QR-02, DA-04, QR-04; allowed work is paper calculations, estimates, documentation, sketches. | No CAD, final BOM, quotes or procurement. | https://github.com/KritvaOS/kritva-mechanical/blob/main/feasibility/INTERN_ASSIGNMENTS.md | Checked 2026-12-13 |
| GOV-04 | Design guidelines | Paper feasibility; material/process options only. Do not finalize material grade, supplier, manufacturing method or cost. | All geometry/loads/price estimates labelled proposed or assumed. | https://github.com/KritvaOS/kritva-mechanical/blob/main/feasibility/DESIGN_GUIDELINES.md | Checked 2026-12-13 |
| GOV-05 | INTERN-01 estimate method | Week 3/4 mass, torque and cost scenarios; pricing snapshot, price sources, currency and assumptions. | Revised 2026-12-05; price snapshot 2026-11-28. | https://github.com/KritvaOS/kritva-mechanical/blob/main/feasibility/interns/INTERN-01/WEEK3_ESTIMATE_METHOD.md | Revised 2026-12-05 |
| GOV-06 | INTERN-01 source register | S01–S22 technical and cost anchors; FX USD/INR 92.9139 on 2026-11-27. | Vendor listings and market proxies are not quotations; foreign shipping/customs excluded. | https://github.com/KritvaOS/kritva-mechanical/blob/main/feasibility/interns/INTERN-01/WEEK3_SOURCE_REGISTER.md | Snapshot 2026-11-28 |
| MAT-01 | 6061 / 6082 aluminum density input | 2700 kg/m³ used for plate and tube mass arithmetic. | Density-based takeoff only; not proof of strength or material selection. | https://www.aalco.co.uk/datasheets/Aluminium-Alloy-6061-T6-Extrusions_145.ashx | Repo source S07; reviewed in source register |
| MAT-02 | 6082-T6 typical elastic / proof data | E = 70 GPa; proof stress = 310 MPa, used only for illustrative stress ratio. | Must verify product form, temper, thickness, certification and applicable design allowable before any engineering use. | https://d2zo35mdb530wx.cloudfront.net/_legacy/UCPthyssenkruppBAMXUK/assets.files/material-data-sheets/aluminium/6082.pdf | Datasheet dated 2016 |
| COST-01 | Planning USD/INR conversion | ₹92.9139 per USD. | Historical conversion from source register; replace only with dated documented FX rate in a separately approved estimate. | https://lawnut.com/usd-inr-reference-rate-today | Reference 2026-11-27 |
| COST-02 | 6061 plate/sheet price proxy | ₹430/kg used in historic cost scenarios. | Not exact tube/extrusion pricing; workbook intentionally leaves tube rate blank. | https://sachiyasteel.com/blog/aluminium-6061-price-list-per-kg-india-usa/ | Price source updated 2026-05-30; snapshot used in repo |
| COST-03 | CNC machine-time proxy | ₹600/hour with estimated hours per concept. | Guide rate and analyst hours, not a shop quotation or process plan. | https://brrightsun.com/2026/11/13/cnc-machining-cost-per-hour-india/ | Source register reviewed 2026-12-05 |
| ASSUMP-01 | Gravity | 9.81 m/s². | Nominal constant used across paper calculations. | — | Workbook 2026-12-13 |
| ASSUMP-02 | Headroom factors | 1.5× and 2.0× sensitivity values only. | Not approved safety factors / not an actuator margin policy. | — | Workbook 2026-12-13 |
| ASSUMP-03 | DA-04 wheel drive | 35 kg upper scenario, 5° grade, 0.5 m/s² accel, Crr 0.05, efficiency 0.75, 50 mm wheel radius, DAF 1.5. | Crr, efficiency and DAF are assumed sensitivities; must be measured or specified. | — | Workbook 2026-12-13 |
| ASSUMP-04 | Structural beam assumptions | 20×20×2 and 40×40×3 square tube; Euler-Bernoulli ideal beams, end conditions as labelled. | No local buckling, torsion, joint stiffness, holes, welds, fatigue, dynamic amplification or material certification. | — | Workbook 2026-12-13 |
| ASSUMP-05 | BOM state | Category-level tracker with historical reference prices and blank quote/supplier fields. | Do not create a procurement-ready BOM or contact vendors until D-003 scope is formally changed. | — | Workbook 2026-12-13 |
