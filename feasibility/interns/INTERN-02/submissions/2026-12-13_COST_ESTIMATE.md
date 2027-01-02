# INTERN-02 submission: Preliminary hardware cost estimate

| Property | Value |
|---|---|
| Author | INTERN-02 (Divagar) |
| Source file | `Divagar_cost_estimation.pptx`, dated 2026-12-13, in the owner's Drive |
| Source SHA-256 | `69dcd3f98d9f8b51e198441a608c05f61047dacfd329af0bbf530ca3a7063c67` |
| Status | PROPOSED; converted automatically, not reviewed |

Paper estimates only. Nothing here is approved, verified or a quotation. Pictures are left out, and the layout may differ from the source. The text below is as submitted, so statements about D-003 reflect the date it was written.

---

HARDWARE COST MODEL  |  KMECH-COST  |  PROPOSED
Preliminary hardware cost estimate
Four concepts: QR-01, DA-02, DA-03 and QR-05

QR-01

DA-02

DA-03

QR-05
Prepared by INTERN-02  |  Owner: Dinesh  |  Version 0.1.0  |  2026-12-13
Repository: KritvaOS/kritva-mechanical  |  Paper-based estimate. No supplier prices or quotations.

#### Notes:
This deck follows the KMECH-COST template. All rupee values are ESTIMATE ranges built from planning assumptions on slide 4. None is a supplier price or a quotation. HOLD D-003 stays in force: no quotations, purchases or procurement.

COST BASIS
What this estimate covers
Hardware only

1
PLANNING CEILING
Structure, actuators, controllers, power, sensors, mechanical parts and other hardware.
₹2,00,000
Currency: INR

2
All values in rupees. Headlines use lakh (₹1 L = ₹1,00,000).
Planning reference only. It is not an approved procurement budget.
Every value is an ESTIMATE

3
A low to high range from written assumptions. Not a supplier price.
Four concepts, one method
Comparisons in this deck show where each range sits against it, nothing more.

4
The same seven categories and assumptions apply to QR-01, DA-02, DA-03 and QR-05.
Paper only under HOLD D-003

5
No quotations, purchases, procurement or spending are authorised.
2

#### Notes:
Cost boundary is hardware only. Planning ceiling of ₹2,00,000 comes from the KMECH-COST template and is a planning reference, not an approved budget.

SUMMARY
Estimated hardware cost against the ceiling

#### Chart

| Category | Low estimate | High estimate | Planning ceiling (₹2.00 L) |
|---|---|---|---|
| QR-01 | 1.47 | 3.48 | 2.0 |
| DA-02 | 1.22 | 2.81 | 2.0 |
| DA-03 | 1.46 | 3.34 | 2.0 |
| QR-05 | 2.13 | 4.92 | 2.0 |
| QR-05 12-act | 2.89 | 6.62 | 2.0 |
What the ranges say
Three ranges straddle the ceiling.
QR-01, DA-02 and DA-03 run from below ₹2.00 L to above it.

QR-05 starts above it.
Its low end is ₹2.13 L. The 12-actuator variant starts at ₹2.89 L.

Each high end is about 2.3× its low end.
The ranges are wide on purpose: no prices are confirmed.
3

#### Notes:
Totals are the sum of the seven category lows and the sum of the seven category highs, so the range is a wide envelope, not a likely band. QR-05 12-act is the 12-actuator variant of the modular quadruped. The ceiling is a planning reference only.

METHOD
Seven planning assumptions drive every number
| ID | Category | Assumption (ESTIMATE, not a supplier price) |
| --- | --- | --- |
| A1 | Structure and materials | Structure is 35% of estimated mass, at ₹5,000 to ₹10,000 per kg of finished prototype part. |
| A2 | Actuators and gearboxes | Unit cost by peak joint need. Class A (≤ 6 N·m): ₹8,000 to ₹18,000. Class B (6 to 15): ₹12,000 to ₹28,000. Class C (> 15): ₹18,000 to ₹40,000. |
| A3 | Controllers and drives | Main controller ₹6,000 to ₹15,000, plus ₹1,000 to ₹2,500 per actuator for a drive. |
| A4 | Power components | Battery, protection, regulation and e-stop, sized by concept mass and base type. |
| A5 | Sensors and cabling | Inertial, contact or force sensing, and harness, by concept function. |
| A6 | Mechanical components | Bearings, fasteners, couplers, wheels or module latches, by concept. |
| A7 | Other hardware | Spares, consumables and fixtures: ₹5,000 to ₹15,000 flat. |
Concept classes under A2: DA-02 and DA-03 are class A, QR-01 is class B, QR-05 is class C, using the peak joint need with the 1.5× planning factor.
4

#### Notes:
These are planning assumptions written by INTERN-02, not supplier data. Replace them as better sources arrive, for example actuator unit costs from kritva-actuator. Peak joint needs and masses come from the earlier concept analysis drafts and are paper estimates.

QR-01  |  FOUR LEGS, 2 DOF EACH
QR-01 Compact Quadruped: ₹1.47 L to ₹3.48 L

| Category | Low | High | Label | Basis |
| --- | --- | --- | --- | --- |
| Structure and materials | ₹11,000 | ₹22,000 | ESTIMATE | A1 |
| Actuators and gearboxes | ₹96,000 | ₹2,24,000 | ESTIMATE | A2 |
| Controllers and drives | ₹14,000 | ₹35,000 | ESTIMATE | A3 |
| Power components | ₹8,000 | ₹20,000 | ESTIMATE | A4 |
| Sensors and cabling | ₹8,000 | ₹20,000 | ESTIMATE | A5 |
| Mechanical components | ₹5,000 | ₹12,000 | ESTIMATE | A6 |
| Other hardware | ₹5,000 | ₹15,000 | ESTIMATE | A7 |
| Subtotal | ₹1,47,000 | ₹3,48,000 | ESTIMATE |  |
ACTUATORS
8

ESTIMATED MASS
≈ 6.3 kg

PEAK JOINT NEED
≈ 11.6 N·m

ACTUATOR CLASS
B (6 to 15 N·m)

Actuators are about two thirds of the range. The class B torque need (≈ 11.6 N·m) is the swing factor for this concept.
5

#### Notes:
QR-01 total range ₹1,47,000 to ₹3,48,000. Mass and peak joint need are paper estimates from the concept drafts. Basis IDs refer to the assumptions on slide 4.

DA-02  |  FIXED BASE, 2 ARMS OF 4 DOF
DA-02 Torso Dual-Arm: ₹1.22 L to ₹2.81 L

| Category | Low | High | Label | Basis |
| --- | --- | --- | --- | --- |
| Structure and materials | ₹17,500 | ₹35,000 | ESTIMATE | A1 |
| Actuators and gearboxes | ₹64,000 | ₹1,44,000 | ESTIMATE | A2 |
| Controllers and drives | ₹14,000 | ₹35,000 | ESTIMATE | A3 |
| Power components | ₹10,000 | ₹25,000 | ESTIMATE | A4 |
| Sensors and cabling | ₹6,000 | ₹15,000 | ESTIMATE | A5 |
| Mechanical components | ₹5,000 | ₹12,000 | ESTIMATE | A6 |
| Other hardware | ₹5,000 | ₹15,000 | ESTIMATE | A7 |
| Subtotal | ₹1,21,500 | ₹2,81,000 | ESTIMATE |  |
ACTUATORS
8

ESTIMATED MASS
≈ 10.0 kg

PEAK JOINT NEED
≈ 5.0 N·m

ACTUATOR CLASS
A (≤ 6 N·m)

Lowest estimate of the four. Low-torque arms keep actuators near half of the total, so structure and power matter more here.
6

#### Notes:
DA-02 total range ₹1,21,500 to ₹2,81,000. Mass and peak joint need are paper estimates from the concept drafts. Basis IDs refer to the assumptions on slide 4.

DA-03  |  WHEELED BASE, 2 ARMS OF 3 DOF
DA-03 Mobile Dual-Arm: ₹1.46 L to ₹3.34 L

| Category | Low | High | Label | Basis |
| --- | --- | --- | --- | --- |
| Structure and materials | ₹27,500 | ₹54,900 | ESTIMATE | A1 |
| Actuators and gearboxes | ₹64,000 | ₹1,44,000 | ESTIMATE | A2 |
| Controllers and drives | ₹14,000 | ₹35,000 | ESTIMATE | A3 |
| Power components | ₹15,000 | ₹35,000 | ESTIMATE | A4 |
| Sensors and cabling | ₹10,000 | ₹25,000 | ESTIMATE | A5 |
| Mechanical components | ₹10,000 | ₹25,000 | ESTIMATE | A6 |
| Other hardware | ₹5,000 | ₹15,000 | ESTIMATE | A7 |
| Subtotal | ₹1,45,500 | ₹3,33,900 | ESTIMATE |  |
ACTUATORS
8

ESTIMATED MASS
≈ 15.7 kg

PEAK JOINT NEED
≈ 3.8 N·m

ACTUATOR CLASS
A (≤ 6 N·m)

The wheeled base lifts structure, power and mechanical lines. Actuators fall to about 43% of the total.
7

#### Notes:
DA-03 total range ₹1,45,500 to ₹3,33,900. Mass and peak joint need are paper estimates from the concept drafts. Basis IDs refer to the assumptions on slide 4.

QR-05  |  SWAPPABLE LEG MODULES
QR-05 Modular Quadruped: ₹2.13 L to ₹4.92 L

| Category | Low | High | Label | Basis |
| --- | --- | --- | --- | --- |
| Structure and materials | ₹18,200 | ₹36,400 | ESTIMATE | A1 |
| Actuators and gearboxes | ₹1,44,000 | ₹3,20,000 | ESTIMATE | A2 |
| Controllers and drives | ₹14,000 | ₹35,000 | ESTIMATE | A3 |
| Power components | ₹10,000 | ₹28,000 | ESTIMATE | A4 |
| Sensors and cabling | ₹10,000 | ₹28,000 | ESTIMATE | A5 |
| Mechanical components | ₹12,000 | ₹30,000 | ESTIMATE | A6 |
| Other hardware | ₹5,000 | ₹15,000 | ESTIMATE | A7 |
| Subtotal | ₹2,13,200 | ₹4,92,400 | ESTIMATE |  |
ACTUATORS
8 (12 variant)

ESTIMATED MASS
≈ 10.4 kg

PEAK JOINT NEED
≈ 22.6 N·m

ACTUATOR CLASS
C (> 15 N·m)

The whole range sits above the ₹2.00 L reference. The 12-actuator variant is ₹2.89 L to ₹6.62 L.
8

#### Notes:
QR-05 total range ₹2,13,200 to ₹4,92,400. Mass and peak joint need are paper estimates from the concept drafts. Basis IDs refer to the assumptions on slide 4. The 12-actuator variant totals ₹2,89,200 to ₹6,62,400: actuators ₹2,16,000 to ₹4,80,000, controllers and drives ₹18,000 to ₹45,000; other lines are unchanged.

COST DRIVERS
Actuators are the largest line in every concept

#### Chart

| Category | Actuators and gearboxes | Structure and mechanical | Electronics, power and other |
|---|---|---|---|
| QR-01 | 160.0 | 25.0 | 62.5 |
| DA-02 | 104.0 | 34.8 | 62.5 |
| DA-03 | 104.0 | 58.7 | 77.0 |
| QR-05 | 232.0 | 48.3 | 72.5 |
| QR-05 12-act | 348.0 | 48.3 | 79.5 |
Actuator share of the total
QR-01:  65%
DA-02:  52%
DA-03:  43%
QR-05:  66%
QR-05 12-act:  73%
Share of the midpoint total. Actuator unit cost is therefore the assumption that matters most.
9

#### Notes:
Values are midpoints of each category range, grouped: structure and mechanical = A1 + A6; electronics, power and other = A3 + A4 + A5 + A7. Percentages are actuator midpoint divided by total midpoint.

SENSITIVITY
What actuator cost keeps a concept inside the ceiling

#### Chart

| Category | Assumed unit cost (midpoint) | Break-even unit cost |
|---|---|---|
| QR-01 | 20.0 | 14.1 |
| DA-02 | 13.0 | 12.8 |
| DA-03 | 13.0 | 8.0 |
| QR-05 | 29.0 | 9.9 |
| QR-05 12-act | 29.0 | 6.0 |
How to read it
Break-even is the average cost per actuator at which the total equals ₹2,00,000, with all other lines at their midpoints.

Assumed cost above break-even means the concept is over the ceiling.

At midpoints all five sit above the ceiling. DA-02 is closest: about ₹12,800 break-even against ₹13,000 assumed, which puts its midpoint total about ₹1,250 over. Real actuator prices could move any of these.
10

#### Notes:
Break-even per actuator = (ceiling minus the midpoints of all non-actuator categories) divided by actuator count. Assumed midpoint is the A2 range midpoint for each concept. Values in rupees thousand: assumed 20, 13, 13, 29, 29; break-even 14.1, 12.8, 8, 9.9, 6, for QR-01, DA-02, DA-03, QR-05, QR-05 12-act. This is a sensitivity check, not a verdict on any concept.

MAJOR COST RISKS
Six things that could move these numbers

1
Actuator unit cost

2
Count and torque class

3
Mass growth
The largest line. Real unit costs from kritva-actuator are not in this model yet.
QR-05 may use 8 or 12 actuators. A torque class change shifts the A2 range.
QR-01 and QR-05 estimates sit about 1.6 to 2.6× above their printed mass targets. Resizing would move structure and power.

4
Drive architecture

5
Power sizing

6
Excluded costs
Integrated or external drivers are undecided. This changes A3 for every concept.
Battery capacity and runtime are assumed. Power lines could change once confirmed.
Tax, duty, shipping, labour and testing are not included. Any of them would add to the totals.
11

#### Notes:
Mass-target gap of 1.6 to 2.6 times is from the earlier mass budget comparison for QR-01 and QR-05. Printed targets are CONCEPT_TARGET values, not requirements.

LIMITS AND NEXT STEPS
Exclusions and decisions for the owner

Not included in any figure
Owner decisions needed
Taxes, import duty and shipping
Labour, design time and CAD
Fabrication, assembly and test rigs
Software and firmware
Contingency beyond the A7 allowance
Source and basis for actuator unit costs
Whether drivers are integrated or external
QR-05 actuator count: 8 or 12
Whether to keep the ₹2,00,000 ceiling as the reference
Review and sign-off of assumptions A1 to A7

HOLD D-003 stays in force. No quotations or purchases. Any next activity needs an explicit owner decision.
12

#### Notes:
Exclusions follow the template: cost boundary is hardware only. Decisions are proposals for the owner; none is approved. Any next activity requires explicit owner decision under HOLD D-003.
