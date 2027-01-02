# Methodology report (interim, 2027-01-01)

Status: DRAFT. Produced by a Claude session for Intern1.

| Status | State |
|---|---|
| Implemented | Yes |
| Validated on one machine by its own checks | Yes |
| Independently reproduced | Partly: a run on the owner's machine on 2027-01-02 (Ubuntu 24.04, Python 3.12.3) passed all 51 checks; whether that meets the brief's criterion 5 is the owner's call. One Gmsh version-change rehearsal passed (`upgrade_comparison_gmsh.md`). |
| Owner-authorised | Yes, within limits: task ROB-MECH-056 registered (PR #123, merged), third-party models only |
| Accepted | No |

This study authorises no Kritva geometry, manufacturing, fabrication or physical testing.

## What was done

`workflows/setup.sh`, `fetch_models.sh`, `run_all.sh` and `validate.sh` run end to end on Ubuntu 24.04 (x86_64, Python 3.13). Tool versions: CalculiX 2.21, Gmsh 5.0.0, CadQuery 2.8.0 (OpenCASCADE 7.9), meshio 5.3.5, NumPy 2.5.5. A full `run_all.sh` takes about 10 minutes on the reference machine. Steps per model: STEP import and inspection, mesh generation with quality statistics, material and boundary conditions, CalculiX solve, result extraction, mesh-convergence check, and checks against the baseline.

## Models (all third-party, fetched at pinned commits, none committed)

The licence column is the repository-level licence file. It is not established that it covers each CAD file (see `models/README.md`).

| Model | Repository licence file | Use |
|---|---|---|
| SO-ARM101 upper arm (TheRobotStudio/SO-ARM100 at 141aea7) | Apache-2.0 | static FEA, modal |
| ODRI lower leg structure (open_robot_actuator_hardware at 66af152) | BSD-3-Clause | static FEA |
| ODRI biped 6-DOF assembly, 355 solids | BSD-3-Clause | CAD-only diversity check (import, inspection, STEP round trip). Not meshed or analysed, so it is not a validation of the full workflow. |

## Results

**Verification against closed-form answers** (a 100 x 10 x 10 mm steel cantilever, textbook constants):

| Check | Finite element | Closed form | Difference |
|---|---|---|---|
| Tip deflection under 100 N | 0.19056 mm | 0.19048 mm | 0.05 % |
| First bending frequency | 833.1 Hz | 835.5 Hz | 0.28 % |

**Validation matrix.** Full CAD-to-mesh-to-solve: SO-ARM101 upper arm (static, modal), ODRI lower leg (static). CAD-only: ODRI biped assembly. The beam check validates the solver pipeline, not the accuracy of any component model.

**Model cases.** The boundary conditions and material values are illustrative placeholders. These numbers show that the workflow runs and converges. They are **not design evidence**: do not quote them as stiffness, stress or frequency of the real parts.

| Case | Setup | Finest mesh | Result | Convergence (last two meshes) |
|---|---|---|---|---|
| SO-ARM101 upper arm, static | fixed shoulder-end patch, 10 N on the far end patch along y, PLA placeholder (E 3500 MPa, nu 0.36) | 67,169 tet10 elements | load-patch displacement 0.092 mm | 0.46 % change |
| SO-ARM101 upper arm, modal | same clamp, placeholder density 1240 kg/m3 | 55,448 elements | first mode 293 Hz | 0.25 % change |
| ODRI lower leg, static | fixed foot end patch, 1 N on the far end patch along x, same placeholder | 188,975 elements | load-patch displacement 2.14 mm | 0.09 % change |

All static runs satisfy force equilibrium (reaction equals load within 5e-7). The ODRI leg is thin-walled (cross-section roughly 60 to 160 mm2), so it is flexible. 1 N keeps the largest displacement at 1.2 % of its size, within the small-displacement limit of the checks.

**CAD.** All three STEP files declare millimetres, contain valid solids, and survive a STEP export and re-import (volume change below 2e-6, all 355 solids of the assembly kept).

**Reproducibility.** Two complete runs on the same machine gave identical metrics, and `validate.sh` passed on both (51 checks). An altered result (3 % higher displacement) made `validate.sh` fail, so the comparison does detect changes. A second machine has since been tried: on 2027-01-02 a Claude agent ran the workflow on the owner's machine (Ubuntu 24.04, Python 3.12.3, fresh clone) and `validate.sh` passed all 51 checks with metrics identical to the baseline. Identical results show repeatability with the same pinned wheels, not the spread between tool builds. Whether that run meets the independent-contributor criterion (brief criterion 5, AC-056-04) is the owner's decision.

## Limitations

- Peak stress is not reported as a result. The maximum von Mises value at integration points sits at the clamp and load patches and does not converge, so the baseline tracks the 99th percentile, which also is not a design value.
- Mesh quality on the two real parts is low in places (minimum SICN 0.016 to 0.05, many small features). Solves and convergence were fine, but a cleaner mesh, for example after defeaturing, is a later improvement.
- Curved second-order elements failed in CalculiX on the arm, so straight-sided tet10 is used. Stresses near curved surfaces are less accurate.
- Material data and loads are placeholders. The arm and leg results must not be quoted as strength or stiffness of the real parts.
- Tolerances in `regression/tolerances.yaml` are starting values taken from one machine, and have not been derived from cross-machine spread: the one second-machine run matched exactly, which gives no spread to derive them from. One Gmsh version change (5.0.0 to 4.15.2, a downgrade) stayed within tolerance by a wide margin (`upgrade_comparison_gmsh.md`); a CalculiX change has not been tried.
- Not done: FreeCAD (not installable through apt in this environment), ParaView rendering, Elmer thermal, OpenFOAM, Project Chrono kinematics, CI wiring, a CalculiX version change, and cross-machine tolerance derivation. A reproduction on the owner's machine was completed (see Reproducibility); whether it counts as independent is for the owner to decide.
- The SO101 full assembly STEP imported with one invalid solid, which is why it was not used. The cause was not investigated.

## Open items needing the owner

The open questions in `README.md` section 8 still apply, in particular where the hold approval is recorded (question 1), task registration (2), licence confirmation for the CAD files (5, 9), the reference install (8) and the independent reviewer (11).
