# DA-02 mechanical component work

**Date:** 2027-01-02
**Status:** Concept CAD. Not released for manufacture. The CAD model files are not in this repository; this document summarises them.
**Task:** Recorded under ROB-MECH-045 as an input to the DA-02 feasibility assessment. The CAD work itself is outside the paper-only scope of ROB-MECH-045 and is not owner-cleared under D-255 (open item 8).

## 1. Summary

The mechanical parts of the DA-02 fixed-base, dual-arm torso robot were modelled in parametric CadQuery and combined into one assembly. Each arm has 4 joints (shoulder yaw, shoulder pitch, elbow, wrist) and a gripper. A one-axis pan head carries the camera.

| Item | Value |
|---|---|
| Shoulder spacing | 600 mm |
| Reach, shoulder to gripper tip | 350 mm (175 + 100 + 75) |
| Torso | 250 deep × 300 wide × 300 mm high |
| Base plate | 250 deep × 360 wide × 10 mm |
| Overall width / height | 670 / 419.5 mm |
| Shoulder pitch axis height | 388.5 mm |
| Estimated mass | 13.2 kg |

## 2. Components

| # | Component | Main details |
|---|---|---|
| 1 | Base plate | Aluminium, about 2.4 kg; 4 × Ø9 clamp holes (M8); M4 to torso posts; 4 × M5 for ballast |
| 2 | Ballast plate | Steel, 160 × 200 × 12, about 3.0 kg |
| 3 | Torso frame and shell | 4 posts (12 × 12), 8 rails, 1.5 mm panels, removable rear cover, electronics tray, two 3 mm shoulder doublers; about 3.4 kg |
| 4 | Shoulder mount (2, same part) | 70 × 70 flange, 4 × M4 on 50 × 50; Ø70 pad with 4 × M4 on a 60 mm circle; about 0.35 kg |
| 5 | Shoulder yaw joint | Ø70 housing, 6807 bearing (35 × 47 × 7), retainer ring, hub, inner clamp ring |
| 6 | Shoulder pitch joint | Yoke with 2 × 6001 bearings at 40 mm centres, Ø12 shaft, actuator cup, upper-arm hub |
| 7 | Upper-arm link | 30 × 2 mm aluminium tube, cut 95 mm; Ø4.5 holes 14 mm from each end |
| 8 | Elbow joint | 2 × 6900 bearings at 30 mm centres |
| 9 | Forearm link | 30 × 2 mm aluminium tube, cut 36 mm; Ø4.5 holes 9 mm from each end |
| 10 | Wrist joint | 2 × 688 bearings at 20 mm centres; tool flange 4 × M3 |
| 11 | Tube end fitting and output flange adapter | 4 × M3 on a 20 mm circle; general-purpose, not used in the assembly |
| 12 | Gripper | Rack and pinion (module 1, 10 teeth), two fingers, 0–30 mm opening, SG90-size servo |
| 13 | Pan head and camera mount | 6806 bearing, SG90-size servo, about 180° pan, manual tilt 0–60° |
| 14 | Cable clips | 30 mm and Ø36; 4 of each |
| 15 | Bearing covers | Pitch, elbow, wrist; 2 of each |
| 16 | Shims and standoffs | 0.5 mm shims in three sizes (4 of each); 16 × 6 mm board standoffs |

## 3. Joint travel checked

| Joint | Range with no clash |
|---|---|
| Shoulder pitch | −40° to +135° from level |
| Elbow | ±95° |
| Wrist | ±95° |
| Head tilt | 0 to 60° |

These are single-joint checks. The full-arm limits are in section 5.

## 4. Analysis results

| Check | Result |
|---|---|
| Full assembly, arms straight and forward | 144 parts, no overlaps |
| Tipping ratio, 20 N forward push at 280 mm | 2.53 with ballast, 1.72 without |
| Tipping ratio, same push at 420 mm | 1.69 with ballast, 1.15 without |
| Holding torque with no payload | Shoulder pitch 1.34, elbow 0.25, wrist 0.02 N·m |
| Shoulder mount stress (hand calculation) | 4.3 MPa; bolt force 76 N |
| Upper-arm tube stress (hand calculation) | 4.4 MPa |

The mass, tipping and holding-torque figures rest on assumed actuator weights. Earlier joint sizing asked for at least 5 N·m at the shoulder pitch actuator, including a 1.5 factor. Reconfirm this once the payload and actuators are fixed. No FEA was run.

## 5. Arm collisions found

Elbow and wrist straight, in 5° or 15° steps. These are the first contacts found.

| Movement | First contact |
|---|---|
| Both arms turned inward, level | Grippers meet at 60° |
| One arm turned inward, level | Hits pan head at 80° |
| One arm turned 45° inward, then lowered | Hits torso top at 20° down |

Starting software limit: inward turn of 55° with the arms level, and 30° when lowering them. Bent elbow and wrist positions are not yet checked.

## 6. Difference from the repository concept targets

The targets below are from `feasibility/concepts/DA-02/README.md` in `kritva-mechanical`. They are indicative and unapproved.

| Item | Concept target | This model |
|---|---|---|
| Overall height | 550 mm | 419.5 mm |
| Overall width | 800 mm | 670 mm |
| Base width | 300 mm | 360 mm |
| Mass | 8–12 kg | about 13.2 kg |

Torso width and depth, shoulder spacing and reach match.

## 7. Open items

1. Choose real actuators and take their dimensions, hole circles, torque and mass from datasheets.
2. Confirm board, servo and camera sizes.
3. Confirm the link split and the payload.
4. Add fasteners for the torso rails and doublers.
5. Reduce backlash at the tube cross bolts (reamed pin or clamp).
6. Analyse bracket stresses.
7. Check the full range of combined arm poses.
8. Get the owner's clearance for the CAD work (HOLD D-003 as clarified by D-255).

## 8. Repository and pull request

This summary is recorded in pull request #122 under ROB-MECH-045. The CAD model files are not committed. `KritvaOS/kritva-mechanical` is public, and CAD there needs a registered, owner-cleared task. The proposed route for the model is:

1. A draft pull request that only proposes a DA-02 concept CAD task.
2. After the owner approves and merges it, a second pull request with the model.

## 9. Main files

These files are not in this repository; they were shared outside it.

| Purpose | File |
|---|---|
| Full 3D model (STEP and STL) | `DA-02_full_assembly_model.zip` |
| Labelled assembly | `DA-02_full_assembly_labelled.png` |
| Torso internals and arm detail | `DA-02_internals_and_arm.png` |
| Overall dimensions | `DA-02_dimensions.png` |

The part drawings, STL and STEP files were shared individually as each part was designed.
