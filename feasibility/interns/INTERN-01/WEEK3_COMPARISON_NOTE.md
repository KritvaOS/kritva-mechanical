# INTERN-01 — Week 3/4 cross-concept comparison note

**Status:** PROPOSED four-concept comparison | Revised 2026-12-05 | HOLD D-003 active

This note compares only DA-01, QR-02, DA-04 and QR-04 using the current paper estimates. Torque figures are the largest 1.5× planning screens in each concept’s calculation, but their poses and load bases differ. None is a continuous actuator rating or validated peak.

| Metric | DA-01 | QR-02 | DA-04 | QR-04 |
|---|---|---|---|---|
| Joint actuator count | 6 | 12 | 10 | 12 |
| Largest 1.5× joint planning screen | 4.77 Nm conditional shoulder-pitch branch; baseline elbow 1.33 Nm | 8.34 Nm hip flexion, 6.30 kg full robot on one leg | 14.64 Nm shoulder pitch at 1.0 kg payload | 11.31 Nm hip flexion at 7.43 kg; 11.42 Nm at rounded 7.50 kg |
| Mass scenario | 6.33 kg nominal, camera and two grippers included | 6.30 kg sensor-excluded; optional camera raises to 6.40 kg | 20.59 kg 24 V economy; 26.19 kg 18 Nm arm scenario | 7.43 kg sensor-excluded; optional camera raises to 7.53 kg |
| Printed mass target | 5–8 kg | 4–6 kg | 25–35 kg | 5–7 kg |
| Economy cost scenario | ₹112,773 | ₹166,503 | ₹175,052 | ₹170,584 |
| Cost-compatible alternative | Six local AK80-8 listings: ₹746,480 | Load-only hybrid: ₹1,138,605; full 12-axis L-role lower bound: ₹1,624,657 | Two 18 Nm shoulder modules: ₹288,202 | Four-axis load-only upgrade: ₹396,885; full 12-axis L-role lower bound: ₹1,628,738 |
| Main constraint | Conditional axis/mounting and stability scenario | Proposed L role conflicts with 10 Nm economy case | 20.59 kg economy mass is 4.41 kg below the 25 kg lower target; 26.19 kg 48 V scenario is within target but changes power architecture | Upper hip-flexion screen and 5–7 kg target conflict |

All economy cost scenarios are below the ₹2,00,000 study ceiling on the same basis, but they do not each meet the concept’s role/load screen. The DA-04 20.59 kg economy mass is below its printed 25–35 kg target; the 26.19 kg scenario reaches the target only by using 48 V arm modules, not by validating a design. QR-02/QR-04 full L-role estimates pair two 18 Nm AK10-9 modules per joint to reach a 36 Nm arithmetic sum; ideal torque addition/load sharing is assumed only for the price lower bound. Couplers, mounts, 48 V integration, freight and customs are excluded. QR-02/QR-04 cost totals include optional camera price; their mass baselines exclude the camera. The S06 Flowntro T25-40 profile is low-confidence third-party information that explicitly says HEBI has not confirmed it; the S05 AK80-8 price is a low-medium-confidence seller-listing sensitivity, not a quote. Every cost model uses S10's ₹600/hour CNC guide rate as a medium-low-confidence planning input and analyst-estimated hours, not a supplier quote. All cost totals are planning estimates, not landed quotations.

## Scoring coverage and sensitivity

EC-05 is NOT SCORED for all four concepts because this package does not show evidence that maps each concept to Kritva Core, Edge, Sense and Motion demonstrations. The remaining six criteria represent 80% of proposed weight. These are unnormalized weighted subtotals, not full scores; the missing 20% is not replaced with zero, midpoint or redistributed weight.

| Concept | Scored weight | Unscored weight | Weighted subtotal / 5 (not normalized) | Baseline total interval if EC-05 later receives 0–5 |
|---|---:|---:|---:|---:|
| DA-01 | 80% | 20% | 2.85 | 2.85–3.85 |
| QR-02 | 80% | 20% | 2.00 | 2.00–3.00 |
| DA-04 | 80% | 20% | 1.85 | 1.85–2.85 |
| QR-04 | 80% | 20% | 1.80 | 1.80–2.80 |

The intervals overlap, so the scored-only subtotal order is not a defensible complete ranking or shortlist. Weight sensitivity was also checked in [COMPARISON_MATRIX.md](COMPARISON_MATRIX.md): a 5-point shift from EC-01 to EC-07 and a separate 5-point shift from EC-04 to EC-02 preserve 80% scored weight, while EC-05 remains unscored. These are sensitivity probes, not approved changes to proposed weights.

## Cost basis and gates

EC-03 and HG-01 use the same economy scenario for every concept: DA-01 ₹112,773 (56.4% of ceiling), QR-02 ₹166,503 (83.3%), DA-04 ₹175,052 (87.5%), QR-04 ₹170,584 (85.3%). The headroom is respectively ₹87,227, ₹33,497, ₹24,948 and ₹29,416. Each is a cost-only, estimate-based HG-01 pass; it does not prove actuator compatibility, landed cost or readiness. Cost-compatible load/role alternatives remain separate under HG-02. The study ceiling comes from [EVALUATION_CRITERIA.md](../../EVALUATION_CRITERIA.md) EC-03 and FREQ-032; it is not a procurement authorization. Freight/customs and some 22.2-to-24 V conditioning are unpriced.

For both quadrupeds, the one-leg full-robot-weight case is a conservative static load-share screen, not a normal gait or dynamic impact load. The hip-yaw force-times-offset case is also a conservative bound because the axis geometry is not approved; neither is a validated torque requirement. QR-04 moment arms are rounded consistently to 0.1 mm.

## Review and CAD boundary

This remains paper-only work under ROB-MECH-044; the concept sketches are illustrative and are not CAD or manufacturing geometry. D-003 remains active. [kritva-program decisions D-003/D-194 at commit 7b5d368](https://github.com/KritvaOS/kritva-program/blob/7b5d368a3192d4efe358e5b55b0a59a2ba0c88ee/v2/DECISIONS.md) record D-194 as accepted by owner Dinesh on 2026-12-04; the CAD workflow policy does not authorize CAD applications to generate Kritva geometry, assemblies, CAD-derived mass properties, FEA, simulation or physical work. A separate owner decision must explicitly define scope before any such work or tool evaluation. The full score details, evidence map and independent gates are in [COMPARISON_MATRIX.md](COMPARISON_MATRIX.md); CP3/CP4 acceptance and the other eight concept assessments remain outside this contribution.