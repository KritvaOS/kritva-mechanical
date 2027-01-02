# Tool-version change rehearsal: Gmsh 5.0.0 to 4.15.2, a downgrade (AC-056-05)

Date: 2027-01-02. Run by a Claude session for Intern1 on the reference machine (Ubuntu 24.04 x86_64, Python 3.13). Status: a single controlled change to an older Gmsh release. It is a version-change rehearsal, not an upgrade to a newer version; the file name and the `upgrade_gmsh4152` run ID are kept as they were first recorded. The run was repeated once on the owner's machine (Ubuntu 24.04, Python 3.12.3, 2 January 2027) with the same element counts, 51 `ok` lines and the same largest difference (9.96e-4), as recorded in the description of pull request 126. The baselines and tolerances were not changed.

## Method

A second virtual environment was built from `toolchain/requirements.txt` with one change, `gmsh==4.15.2` instead of `5.0.0`. Everything else stayed pinned (CalculiX 2.21, CadQuery 2.8.0, meshio 5.3.5, NumPy 2.5.5, same model files and cases). The full workflow ran against that environment and was validated against the committed baselines:

```bash
python3 -m venv /tmp/venv2 && /tmp/venv2/bin/pip install -r <requirements with gmsh==4.15.2>
METHODOLOGY_VENV=/tmp/venv2 RUN_ID=upgrade_gmsh4152 bash methodology/workflows/run_all.sh --skip-fetch
METHODOLOGY_VENV=/tmp/venv2 RUN_ID=upgrade_gmsh4152 bash methodology/workflows/validate.sh
```

Gmsh 4.15.2 is an older release, so this is a downgrade. It exercises the same comparison path as an upgrade. The `METHODOLOGY_VENV` override in `run_all.sh` and `validate.sh` was added for this.

## Result

`validate.sh` passed with 51 `ok` lines and five `note` lines reporting the Gmsh version difference. The meshes changed, so this is a real numerical difference and not a repeat of the same mesh.

| Case | Elements (5.0.0 to 4.15.2) | Min mesh quality (SICN) | Headline metric (relative difference) |
|---|---|---|---|
| beam_validation | 14625 to 14670 | 0.304 to 0.279 | tip deflection 0.190563 mm (8e-9) |
| beam_modal_validation | 6477 to 6496 | 0.301 to 0.303 | first frequency 833.13 to 833.14 Hz (1e-5) |
| so101_upper_arm | 67169 to 67581 | 0.034 to 0.034 | load-patch displacement 0.091993 to 0.092003 mm (1e-4) |
| so101_upper_arm_modal | 55448 to 55379 | 0.016 to 0.008 | first frequency 292.73 to 292.70 Hz (1e-4) |
| odri_lower_leg | 188975 to 188657 | 0.045 to 0.039 | load-patch displacement 2.13686 to 2.13679 mm (3e-5) |

The largest relative differences across all compared metrics were about 1e-3 (maximum displacement of the arm), against the 1 % tolerance, and 2e-4 for the 99th-percentile stress against 5 %.

## What this shows and does not show

- The pipeline detects a tool change (it reported the version difference) and the results stayed within tolerance with wide margin, so the starting tolerances look conservative for a Gmsh change. They have not been tested against a CalculiX change, a different platform's numerics or a larger version jump.
- Mesh statistics moved by under 1 % in element count. The minimum quality of the arm modal mesh halved to 0.008, close to the 0.005 floor in `regression/tolerances.yaml`. A later Gmsh release could cross that floor without any change in the physical results, so the floor may need revisiting when the meshes are cleaned up.
- CalculiX was not changed, because the Ubuntu package provides one version. A CalculiX change remains untested.
- One rehearsal, repeated on a second machine, is evidence for the method, not a tolerance derivation. Cross-machine tolerances are still to be derived.
