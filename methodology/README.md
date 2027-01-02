# Open-source mechanical workflow: understanding and proposal

| Property | Value |
|---|---|
| Document type | Proposal plus the first implementation of the workflow (task ROB-MECH-056, PLANNING_ONLY) |
| Status | See the status matrix below. Implemented, self-validated, authorised within limits (third-party models only), one independent run on the owner's machine; one Gmsh version-change rehearsal; NOT accepted. |
| Scope of this change | This proposal, a first implementation of the workflow on third-party models, and an interim report. No Kritva robot geometry. |
| Licence | Apache License 2.0, as the rest of the repository |

This proposal answers the task brief "Establish Reproducible Open-Source Mechanical Engineering Workflow for KritvaOS". It records how the brief is understood, a candidate toolchain, model selection criteria and candidates, a folder layout, script plans, a regression approach, open questions and a phased plan, so the owner can correct the direction before any build-out.

## Status matrix (2027-01-01)

These statuses are kept separate on purpose.

| Status | State | Evidence or gap |
|---|---|---|
| Implemented | Yes | Scripts, cases, baselines and an interim report are merged (`workflows/`, `simulation/`, `regression/`, `reports/`, PR #108). A merge records a change; it does not accept the task. |
| Validated (own checks, one machine) | Yes | `validate.sh` passes 51 checks; a second run on the same machine matched the baseline; beam results match closed-form answers. This shows the pipeline works, not that the part models are accurate. |
| Independently reproduced | Partly | On 2027-01-02 another Claude agent ran it on the owner's machine (Ubuntu 24.04, Python 3.12.3, fresh clone of `e6baf27`): `validate.sh` passed with 51 checks and a negative check failed as intended (PR comment). Whether this satisfies AC-056-04 ("a person other than the author") is the owner's decision. Identical results show repeatability only, since the same pinned wheels were installed. One tool-version change was rehearsed (Gmsh 5.0.0 to 4.15.2, a downgrade, passed within tolerance; `reports/upgrade_comparison_gmsh.md`); it is a single run, and AC-056-05 is for the owner to judge. |
| Owner-authorised | Yes, within limits | Task ROB-MECH-056 (PLANNING_ONLY) is registered in `planning/TASKS.md` (PR #123, merged 2027-01-02) with the owner's authorisation recorded in section 4.7 there, for third-party models only. Commits for this study now carry `Tasks: ROB-MECH-056`. |
| Accepted | No | Nothing here is reviewed or accepted. |

Coverage of the three models: two have a full CAD-to-mesh-to-solve path (SO-ARM101 upper arm with static and modal analysis, ODRI lower leg with static analysis). The ODRI biped assembly is a **CAD-only diversity check** (import, inspection, STEP round trip). It is not a validation of the full workflow.

Model licences: a repository-level licence file exists in both repositories (`models/model_sources.yaml`), but it is **not established** that each licence covers every CAD file. The SO-ARM100 Apache-2.0 file does not separate hardware from software, and the ODRI repository has no separate CAD licence. Treat CAD licensing as an open question for the upstream authors and the owner. No model file is committed or redistributed here.

What is still missing: a CalculiX version change (one Gmsh change was rehearsed, see `reports/upgrade_comparison_gmsh.md`), the owner's ruling on whether the owner-machine run meets AC-056-04, confirmation that each model licence covers its CAD files, FreeCAD, ParaView rendering, thermal and kinematics studies, cross-machine tolerances, and the owner answers in section 8.

## Local test and validation (for reviewers)

Goal: reproduce the results on a clean Ubuntu 24.04 (x86_64) machine. One such run exists (owner's machine, 2027-01-02, Python 3.12.3, passed); more runs on other machines are welcome, because they are what tests the regression tolerances (status matrix above).

**Prerequisites.** Git, internet access to github.com and PyPI, sudo rights for the system packages, about 5 GB of free disk (models cache 1.8 GB, virtual environment 1.8 GB, results 0.9 GB) and 8 GB of RAM. Python 3.11 or newer with `venv`. The author ran everything on Python 3.13; the default `python3` of Ubuntu 24.04 is 3.12, and a run on 3.12.3 also passed. Please note your version.

**Commands** (from a fresh clone of `main`):

```bash
git clone https://github.com/KritvaOS/kritva-mechanical.git && cd kritva-mechanical
sudo apt-get update
sudo apt-get install -y python3-venv calculix-ccx libglu1-mesa libxrender1 libxcursor1 libxft2 libxinerama1 libfontconfig1
bash methodology/workflows/setup.sh          # venv + pinned packages + version check, about 15 s to 2 min
bash methodology/workflows/run_all.sh        # fetch models, CAD checks, 5 FEA cases, about 10 min
bash methodology/workflows/validate.sh       # checks and baseline comparison, a few seconds
```

The same three steps are available as `make -C methodology setup`, `make -C methodology run` and `make -C methodology validate` (or `make -C methodology all`; `make -C methodology help` lists them). These targets live in `methodology/Makefile` and are separate from the repository's standard gates. Run `setup.sh` without sudo, so the virtual environment belongs to you. Run `validate.sh` only after `run_all.sh` finished.

**Expected output.**

| Command | Last line on success |
|---|---|
| `setup.sh` | `setup OK (platform: ..., python: ...)` after five `ok` lines for gmsh, cadquery, meshio, numpy and CalculiX 2.21 |
| `run_all.sh` | `run_all OK -> .../results/latest` |
| `validate.sh` | `VALIDATION PASSED` after 51 lines starting with `ok` (CAD, beam, arm, leg, modal, baseline) |

**Reading a result.** Exit code 0 means everything passed; any line starting with `FAIL` names the failed check and the script exits non-zero. Two kinds of failure matter: a *physical check* (equilibrium, convergence, beam or frequency against the closed form) points to a broken pipeline or tool; a *baseline comparison* (`... max rel diff ... (tol ...)`) points to a numerical difference against `regression/baseline/`, for example from another CalculiX or Gmsh build. Lines starting with `note` (tool versions differ) or `warn` (mesh size changed) are information, not failures. Small differences on a different machine are expected and are exactly what the tolerances in `regression/tolerances.yaml` are meant to judge.

**Reporting.** Comment on the PR with: `uname -a`, `python3 -V`, the output of `setup.sh`, the full output of `validate.sh`, the wall-clock time of `run_all.sh`, and any `FAIL` or `note` lines with the first error message if a script stopped. Do not edit baselines or tolerances to make a run pass; send the numbers instead.

## 0. Authorisation and hold context

Program decision D-255 (2027-01-01) clarifies that robot-level CAD, assemblies, engineering calculations, FEA and modal simulation, design-review drawings and draft BOMs are permitted digital engineering **under registered, owner-cleared tasks** (see `planning/TASKS.md` note 6 and `planning/CHANGELOG.md` CL-041). It supersedes the earlier reading in this document, which described the D-003 hold and the D-249 lift. Procurement, manufacturing release, fabrication, prototype assembly and physical testing stay separately gated, and V2-M6 stays on HOLD. Some older wording in `docs/CAD_WORKFLOW.md` may still describe the hold.

This study uses **third-party open models only, not Kritva robot geometry**. Its task, ROB-MECH-056 (PLANNING_ONLY, no program weight), and the owner's authorisation are recorded in PR #123, which has merged, so the task is registered on `main`; earlier commits of this study carry `Tasks: None` because the task did not exist yet. This study authorises no Kritva geometry, manufacturing, fabrication or physical testing.

Earlier in this thread the implementation was run before a task existed, based on a relayed approval, and the owner's review correctly pointed out that the requester's instruction to move between phases did not waive task registration.

## 1. Understanding of the objective

**Objective.** Show that mechanical design and engineering analysis for the Kritva Robotics platform can be done with openly licensed models and open-source tools, and leave behind a methodology the community can reuse. The primary deliverable is a reusable, scripted, version-controlled workflow in this repository. A tool comparison report on its own does not meet the brief.

**In scope.** Mechanical CAD (import, inspect, modify, assemble, STEP/STL exchange), mesh generation and validation, static structural FEA, modal analysis, thermal analysis where applicable, and motion or kinematics simulation. Electronics and PCB work (KiCad) is out of scope.

**Completion criteria (from the brief, restated).**

1. Chosen models (two minimum, three preferred, see section 3) with a documented and verified licence each.
2. An installed, working open-source toolchain.
3. At least one completed structural FEA.
4. All inputs and scripts committed.
5. Another contributor reproduces the results from the documented instructions.
6. Enough version information to compare results after tool upgrades.

**Our interpretation of "complete".** For item 5, we propose CI or a clean container run by someone other than the author, with logs kept. For item 3, "successfully" means the solver converged, the result passes a hand-calculation or analytic sanity check, and mesh convergence is shown. A coloured plot alone does not count, consistent with principle 5 in `docs/CAD_WORKFLOW.md` (a model that renders is not evidence).

**Multi-model validation objective (proposed).** Please assess whether the complete workflow can be exercised on **at least two and preferably three distinct third-party mechanical models**, subject to the hold and licence approvals in section 0. The intent is to validate that the methodology generalises beyond one convenient example, not to increase the scope of Kritva robot design. Prefer models with different characteristics: (a) a single structural link or bracket, (b) a joint or actuator subassembly, and (c) a small robotic arm or limb assembly. If three suitable, licensed models cannot be found, explain the limitation and propose the smallest credible alternative. Do not create or modify Kritva robot geometry.

## 2. Candidate toolchain and preliminary assessment

**Outcome (see `toolchain/tool_evaluation.md`).** Used: CadQuery (instead of FreeCAD), Gmsh, CalculiX, meshio. Not evaluated: FreeCAD (no apt candidate in the reference environment), Elmer, OpenFOAM, Chrono, ParaView rendering. The assessment table below is the original desk assessment.

This is a desk assessment. Licences and capabilities below are from our general knowledge and public documentation, not yet verified against each tool's current release. Phase 0 (section 9) verifies each row and records the source and date in `toolchain/tool_evaluation.md`. Versions are not chosen here.

| Tool | Role | Licence (to verify) | Automation | Preliminary view |
|---|---|---|---|---|
| FreeCAD | STEP/STL import, inspect, edit, assembly, FEM workbench front end | LGPL-2.1+ | Python API, headless `freecadcmd` | Recommended as the CAD hub. Risks: binary `.FCStd`, version-dependent workbenches, Assembly workbench maturity. |
| CadQuery or build123d | Scripted parametric edits, STEP export | Apache-2.0 | Pure Python | Optional. Fits the git-friendly "modification" step better than the GUI. Keep as a comparison, as `docs/CAD_WORKFLOW.md` already lists both. |
| Gmsh | Mesh generation, quality metrics | GPL-2+ (with linking exception) | Python API, CLI `.geo` | Recommended. Scriptable, reads STEP via OpenCASCADE, gives mesh statistics. |
| CalculiX | Structural FEA: static, modal, thermal, contact | GPL-2+ | CLI, text `.inp` deck | Recommended solver for the mandatory structural study. Mature and deterministic. |
| Elmer FEM | Multiphysics, thermal and coupled | GPL-2+ | CLI, `.sif` files | Second solver for cross-checking and thermal. Heavier install, lower priority. |
| OpenFOAM | CFD | GPL-3 | Case dictionaries | Defer. Only if a Kritva use case needs airflow or cooling, not a robotics structural need. |
| Project Chrono | Multibody dynamics, kinematics | BSD-3 | C++ and PyChrono | Candidate for the motion study (phase 3). Packaging of PyChrono needs checking. |
| ParaView (and PyVista) | Visualisation, scripted screenshots | BSD-3 (PyVista MIT) | `pvpython`, headless | Recommended for results. Use `meshio` or `ccx2paraview` for conversion. |
| Supporting | Python, `numpy`, `meshio`, `pyyaml` | permissive | | Pinned with a lock file. |

**Integration path (proposed).** Model file, then FreeCAD (or CadQuery) for inspection and modification, then STEP, then Gmsh mesh (`.msh`), then conversion to a CalculiX `.inp` deck, then CalculiX (`.frd`, `.dat`), then extraction to JSON metrics and ParaView images. FreeCAD's FEM workbench can drive Gmsh and CalculiX directly. We propose scripting the chain ourselves with plain text decks, because decks diff cleanly in git and avoid coupling to one FreeCAD version, and using the FEM workbench as a cross-check.

**Selection criteria** follow the brief, in this order: open licence, Linux support, scripting, inter-tool integration, community and documentation, reproducibility, and robotics suitability. Weights are not proposed yet. `docs/CAD_WORKFLOW.md` section 5 has proposed weights and mandatory pass/fail checks for CAD tools; we suggest reusing that scheme and not inventing a second one (question 6 in section 8).

**Interchange formats.** STEP (AP203/AP214/AP242) is the authoritative exchange, STL is for meshes and printing only, and BREP and `.msh` are intermediates. Each is tested for unit handling and round-trip fidelity in phase 1.

## 3. Model selection

**Criteria.** A model is accepted only if all mandatory items hold:

1. *Mandatory:* a licence file exists in the source repository and is recorded with its commit hash. A licence badge, a web page statement or a marketplace listing is not enough.
2. *Mandatory:* the licence allows modification and redistribution of the files we commit, or we commit only a download script plus a checksum.
3. *Mandatory:* a solid STEP (or other editable B-rep) is available, not only meshes.
4. The licence covers the CAD files, not only the software. Hardware projects often split these.
5. Robotics relevance: an arm, a joint, an actuator or a leg.
6. Moderate complexity: roughly 10 to 50 parts, with a single part or sub-assembly suitable for a structural case.
7. Needs a plausible modification (for example a bracket or link) that makes the workflow non-trivial.
8. Loads and boundary conditions are easy to justify, so the result can be checked by hand.

**Candidates and outcome.** Licence files and STEP contents were read from clones on 2027-01-01 (`models/model_sources.yaml`).

| # | Model | Repository licence file | Outcome |
|---|---|---|---|
| A | SO-ARM101 upper arm (TheRobotStudio/SO-ARM100) | Apache-2.0, does not separate hardware from software | Used: static and modal FEA. STEP files exist. Whether the licence covers the CAD files is **open**. |
| B | ODRI lower leg and biped assembly (open_robot_actuator_hardware) | BSD-3-Clause, no separate CAD licence, copyright years differ between LICENSE and README | Used: lower leg static FEA; biped assembly CAD-only check. STEP files exist (an earlier draft of this document wrongly said none). CAD licence coverage is **open**. |
| C | Other alternatives | not screened | Not used. Two models with a full path plus one CAD-only model were enough for this round. |

**Outcome vs criteria.** Criteria 1 and 3 were met by all used files. Criterion 2 is met by download-only handling. Criterion 4 (licence covers CAD) is **not established** and stays an open question for the upstream authors and the owner. Model files are not committed or redistributed.

**Redistribution policy.** If the licence allows it, commit the unmodified original under `models/original/` with its LICENSE and a NOTICE. If it is unclear, commit only the download URL, commit hash and SHA-256 and let `setup.sh` fetch it. Modified derivatives carry the same licence and a change log.

**Validation coverage across models.** The proposed minimum is two models, with three preferred. The selected set should exercise different workflow features rather than three near-identical assemblies. For each model, record: import and STEP round-trip outcome; geometry and unit checks; meshing success and quality metrics; solver setup and completion where the model supports a defensible analysis; result sanity checks; and whether the workflow can be rerun from a clean environment. At least one model must complete the full structural FEA path, including mesh convergence and a hand-calculation or analytic check. Where practical, run the same structural case pattern on a second model; for the third, a documented end-to-end CAD-to-mesh-to-validation run is acceptable if a meaningful FEA case cannot be justified. Do not invent material properties, loads or constraints to force a result.

**Overlap with Kritva's own design.** `docs/CAD_WORKFLOW.md` reserves the licence of Kritva's own CAD files as an open decision. The demonstration uses no Kritva robot geometry, and we suggest saying so in the model README.

## 4. Proposed folder layout

This is the layout as implemented (it differs from the brief's layout in the ways noted below).

```text
methodology/
  README.md                    proposal, status, local test instructions
  .gitignore                   .venv, models/cache, results/*
  toolchain/
    tool_evaluation.md  tool_versions.yaml  requirements.txt
  models/
    README.md  model_sources.yaml   (cache/ is git-ignored)
  cad/scripts/inspect_step.py
  simulation/structural/
    cases/*.yaml               static and modal cases
    scripts/run_case.py        Gmsh mesh + CalculiX + metrics (meshing lives here)
  workflows/
    setup.sh  fetch_models.sh  run_all.sh  validate.sh
    lib/  check_versions.py  fetch_models.py  validate.py
  regression/
    baseline/  tolerances.yaml  compare.py
  results/README.md            outputs are git-ignored
  reports/methodology_report.md
```

Not implemented from the earlier proposal: a separate `meshing/` script folder, `simulation/thermal` and `dynamics`, `toolchain/installation/` (container recipe), and `models/original/`.

Changes from the brief: a `regression/` folder for section 6 of the brief, and generated outputs are git-ignored, with only small baseline metrics committed. Large binaries (`.frd`, `.msh`, `.FCStd`) stay out of git unless the owner wants an artefact convention (open item in `planning/CHANGELOG.md`, item 6).

## 5. Script plan

**Implemented vs planned.** The scripts below are implemented except where noted: there is no container image (setup uses a Python virtual environment plus apt packages), CAD preparation, meshing and solving are stages inside `run_case.py` and not separate commands, and `run_all.sh` runs fixed cases and does not take a model ID yet.

Shell scripts should explicitly use Bash (for example, `#!/usr/bin/env bash` with `set -euo pipefail`) or use strictly POSIX-compatible syntax; `pipefail` is not POSIX shell. Python scripts use Python 3. All scripts print the tool versions they use.

- **`setup.sh`.** Checks the OS and verifies the pinned environment. Prefer a pinned Docker or Podman image (container recipe under `toolchain/installation/`) with a recorded image digest. A documented host-install route may be provided as a fallback. Every tool gets a version check against `tool_versions.yaml`. If a tool cannot be installed automatically, the script prints the manual step and fails; it never continues silently. Model acquisition should be a separate explicit step, not an unexpected side effect of environment setup.
- **Model preparation.** A dedicated command or script fetches only the selected, pinned model revisions, verifies SHA-256 checksums and licence/attribution metadata, and fails closed on a mismatch. Network access is not needed during analysis or validation after inputs are staged.
- **`run_all.sh`.** Runs the stages in order for a specified model: CAD inspection and permitted modification, STEP export/round-trip checks, mesh, solve, post-process and report. Each stage writes inputs, outputs and logs into `results/<model-id>/<run-id>/`, with a `run_manifest.json` (tool versions, model commit, parameters, timestamps, OS, host architecture and container digest). It should accept a model ID so the same workflow can be run independently on each selected model.
- **Individual workflows.** CAD preparation, meshing, structural analysis, modal analysis and validation should each be independently executable as well as callable from `run_all.sh`.
- **`validate.sh`.** Checks expected outputs, solver completion, mesh quality, sanity checks (reaction forces equal applied loads, hand-calculation comparison and mesh convergence) and model-specific metrics against the appropriate baseline/tolerance. Exit code is 0 only if all required checks pass; otherwise it exits non-zero with a clear reason. An unimplemented stage must fail, never pass, consistent with `AGENTS.md`.
- **Not done by these scripts:** no sudo without a visible prompt, no unpinned downloads, and no network use during analysis or validation.

The new scripts would be additional to the repository's `make` gates, which are all NOT_IMPLEMENTED today. Whether to wire `methodology/workflows` into those gates is a question for the owner (question 7 in section 8).

## 6. Reproducibility and regression tolerance

**Capture per run** (in `run_manifest.json` and a metrics file): tool names, versions and build source; container image digest; model source, commit and SHA-256; simulation parameters (material, loads, constraints, solver options); mesh statistics (nodes, elements, element type, min/max quality, aspect ratio, Jacobian); result metrics; log file hashes.

**Comparison rule.** Never compare result files byte for byte. Compare extracted scalar metrics against the baseline with per-metric tolerances in `tolerances.yaml`, for example:

| Metric | Proposed comparison | Starting tolerance (to be set from data) |
|---|---|---|
| Geometry volume, bounding box, mass | relative | 0.1 % |
| Mesh node and element counts | informational, warn on change | warn at 5 % |
| Mesh minimum quality | absolute floor | fixed floor, not a diff |
| Max displacement | relative | 1 % |
| Max von Mises stress | relative, read at a defined point or averaged region | 2 to 5 %, larger at stress concentrations |
| First N natural frequencies | relative | 1 % |
| Reaction force balance | relative to applied load | 0.1 % |

These numbers are placeholders. They are set after running the baseline at least twice on different machines, so we know the real spread, and they are recorded with a decision reference, following the repository's rule that a re-baseline needs a changelog entry. A peak stress at a singularity is not mesh-converged, so the comparison uses a region average and a fixed mesh, and we also report the mesh-convergence trend.

**Upgrade procedure.** Change the version in `tool_versions.yaml`, rerun `run_all.sh`, run `compare.py` against the baseline, and read the diff report. Within tolerance: record the new versions. Outside: investigate, then either fix the cause or re-baseline with a recorded reason. A CI job (later) runs the comparison on a schedule against the latest tool releases to warn early.

## 7. Risks

| Risk | Effect | Mitigation |
|---|---|---|
| Mechanical hold conflict (section 0) | Work could breach D-003 wording | Owner decision before phase 1. |
| Model licence unclear or CAD not covered | Cannot redistribute, or cannot use | Licence file and commit verified in phase 0, fall back to download-only. |
| Downloaded model is mesh only | No clean geometry for meshing | Require STEP as a mandatory criterion. |
| FreeCAD version drift (Assembly, FEM workbench) | Scripts break on upgrade | Pin, use the Part and STEP layer, and test upgrades through the regression flow. |
| Solver differences across platforms | Numerical noise | Tolerances from measured spread, container image. |
| Printed-polymer parts have no standard material data | Result looks precise but is not | Use a documented placeholder material, label it, and do not present results as design values (`AGENTS.md`: do not invent material or load values). |
| PyChrono or Elmer packaging | Install not automatic | Move those to an optional phase. |
| No Kritva robot design yet | Results can be mistaken for robot results | Label the study as methodology validation only. |
| Fewer than two or three suitable models pass licence/format checks | Workflow generality is not demonstrated | Screen multiple candidates in phase 0; document exclusions and obtain owner approval for any reduced model count. |
| Different model complexity causes inconsistent test coverage | Comparisons become misleading | Define a per-model validation matrix and common checks; distinguish full FEA coverage from CAD/mesh workflow coverage. |
| Large binary results in git | Repository growth | Generated outputs git-ignored, baselines kept small. |

## 8. Open questions for the owner

1. **Hold and authorisation.** Superseded by D-255 and the task 056 record (PR #123, merged). Remaining: update `docs/CAD_WORKFLOW.md` wording if the owner wants it. Earlier status: approval of a third-party model study was relayed by Intern1 on 2027-01-01, not seen directly. Still open: where the owner records it (decision reference or changelog entry), and which wording in `docs/CAD_WORKFLOW.md` should change so that it no longer says all FEA and CAD work is on hold.
2. **Task and milestone.** Answered: ROB-MECH-056, ROB-M0, PLANNING_ONLY (PR #123, merged).
3. **Model set.** Can the contributor running this workflow screen and, if licensing and file-format checks pass, validate the workflow on at least two and preferably three distinct third-party mechanical models (for example a link/bracket, a joint/actuator subassembly and a small arm/limb assembly)? If three are not feasible, what prevents it, and what two-model coverage is achievable?
4. **Model choice.** Is the SO-ARM100 family acceptable as one candidate, or does Kritva prefer an actuator or leg model closer to its platform?
5. **Model fallback.** If no suitable model has a clear licence on its CAD files, is a download-only approach acceptable?
6. **Tool scoring.** Reuse the weights and pass/fail checks proposed in `docs/CAD_WORKFLOW.md` section 5?
7. **Gates.** Should `validate.sh` be wired into the `make` gates, and is CI for it wanted (governance files are owner-controlled)?
8. **Execution environment.** The implemented reference is Ubuntu 24.04 with a Python virtual environment and apt packages (Python 3.13 and 3.12 both ran). Is a container also wanted?
9. **Repository visibility.** GitHub reports the repository as public while the README says visibility is undecided. Redistributing third-party model files in a public repository has licence consequences.
10. **Artefact storage.** Where do large results go (Git LFS, releases, none)?
11. **Reviewer.** Who is the independent reviewer for the results (the repository has an open reviewer role)?

## 9. Phased plan

Each phase ends with a review. The next starts only after approval.

| Phase | Content | Exit |
|---|---|---|
| 0. Align and verify | Owner answers section 8. Verify licences and CAD-file coverage for multiple candidate models and each candidate tool from source clones. Fill `tool_evaluation.md` and `model_sources.yaml`; select two models minimum, three preferred, with complementary complexity. | Owner approves the hold interpretation, model set and toolchain. |
| 1. Environment and CAD | Container and `setup.sh`. For each selected model: fetch pinned source, inspect, import, check units/geometry, and perform only permitted third-party model modifications. Check STEP round-trip and assembly structure. | Clean environment works, and the CAD/import/export checks pass for at least two models. |
| 2. Mesh and structural FEA | Run Gmsh meshing and quality checks on each selected model where applicable. Complete at least one defensible CalculiX structural case with hand/analytic sanity check and mesh convergence; repeat the structural path on a second model where practical. | At least two models pass the agreed CAD-to-mesh workflow; at least one completes validated structural FEA. Any coverage gap is explained. |
| 3. Modal and optional analyses | Complete modal analysis on at least one suitable model; add thermal or dynamics only where a defensible use case and inputs exist. | Modal results pass documented sanity checks, or the limitation is recorded with evidence. |
| 4. Cross-model regression | Record per-model baselines and tolerances; run `compare.py`; repeat the workflow on a clean machine/container. Exercise an upgrade of at least one tool and report cross-model differences. | Model-by-model validation matrix and upgrade comparison are documented. |
| 5. Report and independent reproduction | Produce `methodology_report.md` with selected/rejected models, licence evidence, workflow results, limitations and reproduction instructions. Have an independent contributor reproduce the agreed tests. | At least two models demonstrate the workflow; three are preferred. Completion criteria in section 1 are met or remaining gaps are explicitly accepted by the owner. |

Implementation status against these phases: phase 0 done except owner answers to section 8; phase 1 done (no container); phase 2 done for two models (the third is CAD-only); phase 3 modal done on the arm and the beam, thermal and kinematics not done; phase 4 baselines done and one Gmsh version-change rehearsal (5.0.0 to 4.15.2, a downgrade; `reports/upgrade_comparison_gmsh.md`), but no CalculiX version change and no cross-machine tolerance derivation (AC-056-05 for the owner to judge); phase 5 report is interim and the independent reproduction is partial (see the status matrix).

Status: phases 0 to 4 have a first implementation (see the status matrix and the report); phase 5 is partly done. Authorisation is recorded (task 056, PR #123, merged). The two-model minimum and three-model preference are proposed validation targets, not permission to begin work or to bypass any licence, task-registration or mechanical-hold requirement.

## 10. What this study does not do

It adds no Kritva robot geometry, and authorises no manufacturing, fabrication or physical testing. Sections 2 and 3 started as a desk assessment and now carry the outcome notes above.
