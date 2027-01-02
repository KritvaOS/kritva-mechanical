# INTERN-02 submission: Calculation summary: DA-02, DA-03, QR-01, QR-05

| Property | Value |
|---|---|
| Author | INTERN-02 (Divagar) |
| Source file | `Divagar_calc_result.docx`, dated 2026-12-08, in the owner's Drive |
| Source SHA-256 | `6af7c3084739c7ee194eb46f686af418e28e19df5f5585a0d73dffedc1d811c3` |
| Status | PROPOSED; converted automatically, not reviewed |

Paper estimates only. Nothing here is approved, verified or a quotation. Pictures are left out, and the layout may differ from the source. The text below is as submitted, so statements about D-003 reflect the date it was written.

---

## Simple Calculation Summary: DA-02, DA-03, QR-01, QR-05

Owner: Dinesh. Intern: INTERN-02. 8 December 2026. ESTIMATE only, paper calculation. HOLD D-003 remains active.

### How the numbers were found

* **Torque** at a joint = weight x distance from the joint. Moving it fast adds inertia x acceleration.
* **Required torque** = peak torque x 1.5 (planning factor, not a validated margin).
* **Legs:** the foot carries a share of the robot's weight (W/4 standing, W/2 on two feet). Joint torque = foot force x distance to the joint, doubled for motion.
* **Parts** (tubes, bearings, bolts) are sized so they stay well below their limits under these loads.

### Results

| **Concept** | **Weight** | **Biggest load** | **Torque needed (x1.5)** | **Main parts needed** |
| --- | --- | --- | --- | --- |
| DA-02 Torso Dual-Arm | 10.4 kg | Shoulder holding 0.2 kg at 350 mm: 2.64 N·m | 5.0 N·m | Aluminium arm tubes (20 x 1.5 mm or bigger), small bearing pair per joint, M3/M4 bolts, about 3 kg ballast, simple gripper |
| DA-03 Mobile Dual-Arm | 16.1 kg | Turning on the spot: 2.5 N·m per wheel side | 3.8 N·m | 8 mm axles, wheel support bearings, belt on each side, 3 mm chassis plate, yaw bearing |
| QR-01 Compact Quadruped | 7.1 kg | Knee on two feet: 3.84 N·m | 11.5 N·m | Aluminium leg tubes, bearings that take side loads, M3 bolts, rubber foot pads |
| QR-05 Modular Quadruped | 9.5 kg (8-DOF), 11.4 kg (12-DOF) | Knee on two feet: 6.3 N·m (8-DOF), 7.5 N·m (12-DOF) | 18.8 / 22.5 N·m | Aluminium leg tubes, bearings, M4 bolts, abduction bracket (12-DOF only) |

### What each result means

**DA-02.** The shoulder works hardest because the arm is stretched out. The actuator has room (peak 14 N·m against 5.0 needed). The robot can tip forward with both arms out (tipping ratio 1.33 against a 20 N push), so add about 3 kg of ballast, widen the base, or clamp it to the table.

**DA-03.** Driving up a 5 degree slope needs only 0.58 N·m per side. Turning on the spot is the hard case and needs tyre friction of at least 0.65. Stability is good (tipping ratio 2.3 or more). Runtime is about 4.3 hours on the planned battery. Each side needs a belt or chain, because one wheel actuator drives two wheels.

**QR-01.** Knees need 11.5 N·m, close to the stand-in's 14 N·m peak. The hips need 6.2 N·m, just above the 6 N·m the stand-in gives, so they are borderline. There is no abduction joint, so side loads go through the hip bearings. Runtime is about 1.4 hours.

**QR-05.** The knees need 22.5 N·m (12-DOF) or 18.8 N·m (8-DOF), above the 14 N·m stand-in, so a stronger actuator is needed. The 12-DOF version also needs about 20 N·m at the abduction joints. Runtime is about 1.4 hours.

### Things to remember

* These numbers use assumed masses and dimensions. Re-run them with real CAD mass data once it is authorised.
* Gait, impacts and fatigue are not covered.
* No purchase, detailed CAD or fabrication without an explicit owner decision (HOLD D-003).

Fuller step-by-step working is in Concept\_Calculations\_Clear.docx.
