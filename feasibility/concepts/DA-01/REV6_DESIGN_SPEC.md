# DA-01 — Rev6 Parametric Concept Design Specification

**Concept:** Fixed tabletop dual-arm  
**Maturity:** Rev6 preliminary parametric concept assembly. Not a manufacturing or procurement release.  
**Authoring format:** CadQuery Python source, STEP assembly export, STL review mesh.  
**Units and axes:** mm; right-handed X forward, Y left, Z up (document convention D-192).  
**Revision date:** 2026-12-25

## 1. Design intent and source targets

Base 300 × 250 mm; arm reach 350 mm each; overall span target 700 mm; overall height 400 mm.

All dimensions above remain concept targets unless explicitly accepted in the programme baseline. The supplied Rev3 deck contains rendered views only. The native design source and original coordinate frame were not provided. This Rev6 model is therefore a new, static, parametric interpretation with its own disclosed axes and assumptions, not a reconstruction of the unavailable original native model.

## 2. Generated static assembly envelope

| Axis | Bounding dimension | Coordinate interpretation |
|---|---:|---|
| X | 250.0 mm | Forward / body length direction |
| Y | 910.0 mm | Left / lateral direction |
| Z | 400.0 mm | Up / height direction |

**Measurement method:** exported STEP was re-imported with CadQuery; the bounding box of the resulting assembly union was read. This is a reproducible software measurement of this geometry only. It is not a conformance check and not a native source measurement from Amar's Rev3 file.

**Envelope reconciliation:** Model axes follow X forward, Y left, Z up. The base is 300 mm wide (Y) and 250 mm deep (X). Overall arm span is Y=910 mm, 210 mm larger than the 700 mm concept target. The target requires owner clarification: whether 700 mm is shoulder-to-shoulder, total reach, or full outboard envelope. Current model places shoulder centres at Y=±105 mm and tool datums at Y=±455 mm. The arms are not attached: each upper arm is 42 mm from the top cover and no shoulder mount is modelled, so the assembly is three separate connected groups (REV6-N-03, open).

## 3. Parametric assembly contents

fixed base and tabletop support; central enclosure; two 3-link arms; joint envelopes; optional tool/gripper and mast/camera reservations.

The full named component list and conceptual maturity are in `REV6_DESIGN/PART_REGISTER.csv`. Geometry is a simplified envelope model. Joint/actuator spheres, bosses and cylinders are placeholders to reserve assembly space and visualize likely load-path locations; they are not actuator products or engineered joints.

## 4. Joint architecture placeholder

6 baseline revolute placeholders: shoulder yaw, elbow pitch, wrist pitch per arm. 2 optional gripper channels; not part of baseline.

Frame and signs, decided by the owner on 2026-12-31: the front is +X and left is +Y. Joint axes point the same way on the left and right arms, so one positive command turns both arms' joints in the same direction and a mirrored pose needs opposite commands. The wrist motion, pitch or roll, is not decided: the register says pitch (X) and the model shows a roll axis (Y).

See `REV6_JOINT_FRAME_REGISTER.csv` for origin and axis vectors. All other values are provisional visualization conventions. Zero pose, allowable range, hard stops, gear ratio, torque/speed, duty and thermal ratings require owner/source-controlled confirmation. The STEP is not kinematically constrained; it is a static assembly of solids.

## 4A. Parametric joint-cartridge detail

Each joint envelope now contains separately named CAD solids for a scaled motor/gearcase shell, annular bearing-cartridge placeholder, output-face flange with a four-hole visual pattern, and output-shaft placeholder. The overall spherical keep-out remains for clearance visualization. These subcomponents are intended to make assembly hierarchy, service envelopes and likely mating interfaces explicit in the STEP export.

The proportions scale from the joint keep-out radius and are not selected product dimensions. No bearing series, shaft spline/key, bolt standard, fastener size, bolt-circle diameter, material, preload, rated torque or fit is specified. The four flange holes are a visual layout cue only; do not infer an M3/M4/M5 interface from them. Replace with source-controlled manufacturer geometry and a released mechanical interface before load or manufacturing review.

## 5. Mechanical interface definition

`REV6_MECHANICAL_INTERFACE_REGISTER.csv` captures the principal parent/child relationships, but actual datum targets, mating faces, bolt patterns, fits, fastener classes, torque/preload, bearing seats, shaft geometry, allowable loads and service clearances remain TBD. Each interface requires a controlled interface control drawing or equivalent source geometry before detailed design or release.

## 6. Harness and electronics packaging

The CAD volumes reserve only conceptual internal packaging. No verified board outline, connector keep-out, heat rejection, cable bend radius or motion loop is included. `REV6_HARNESS_CONNECTOR_REGISTER.csv` separates low-voltage driver signals from motor power wiring; connector models, cable lengths, wire sizes, bend/twist limits, flex life, shields and strain relief remain owner/datasheet inputs.

## 7. Files in this concept folder

- `REV6_DESIGN/model.py` — editable CadQuery parametric source; model parameters and assembly hierarchy are visible in code.
- `REV6_DESIGN/DA-01_REV6_ASSEMBLY.step` — neutral solid/assembly exchange.
- `REV6_DESIGN/DA-01_REV6_ASSEMBLY.stl` — mesh preview only; not authoritative CAD.
- `REV6_DESIGN/DA-01_REV6_ASSEMBLY_PREVIEW.png` — rendered static review image.
- `REV6_DESIGN/MODEL_CONFIG.json` — dimensions, target basis, assumptions and exclusions.
- `REV6_DESIGN/PART_REGISTER.csv` — named conceptual part register.
- `REV6_JOINT_FRAME_REGISTER.csv` — provisional joint origins / axes / channel assignments.
- `REV6_MECHANICAL_INTERFACE_REGISTER.csv` — parent/child interfaces and missing data.
- `REV6_HARNESS_CONNECTOR_REGISTER.csv` — signal harness definition inputs.
- `REV6_CHANNEL_MAP.csv` — actuator/drive channel map to shared CIB-16.
- `REV6_ELECTRICAL_DESIGN.md` — per-concept electrical integration basis.
- `REV6_VERIFICATION_MATRIX.csv` — test and review plan; not-run statuses are retained.

## 8. Required engineering closure before release

1. Owner accepts concept datum, coordinate frame, pose, and all target discrepancies.
2. Actuator owners provide version-controlled native envelopes, mounting datums, electrical contracts and load envelopes.
3. Mechanical owner defines joints, hard stops, bearings, shafts, fasteners, fits, materials and load cases.
4. Electrical owner supplies PCB, battery/BMS, driver, sensor and harness source interfaces with revision hashes.
5. Complete kinematic mates, full-range collision/swept envelopes, cable sweeps, service access and thermal keep-outs.
6. Complete traceable mass/inertia and structural calculations; FEA only with validated material/contact/boundary inputs.
7. Independent mechanical/electrical review and all required safety reviews recorded.

**Status:** PROPOSED / NOT_RELEASED_FOR_MANUFACTURE. Do not use this model for production, fabrication, procurement, load rating, robot safety or compliance claims.
