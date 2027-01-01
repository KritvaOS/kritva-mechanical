# Open-source mechanical workflow: understanding and proposal

| Property | Value |
|---|---|
| Document type | Proposal for alignment (docs only) |
| Status | PROPOSED. Nothing in this document is implemented, run or accepted. |
| Scope of this change | This file only. No scripts, models, meshes or results are added. |
| Licence | Apache License 2.0, as the rest of the repository |

This proposal answers the task brief "Establish Reproducible Open-Source Mechanical Engineering Workflow for KritvaOS". It records how the brief is understood, a candidate toolchain, model selection criteria and candidates, a folder layout, script plans, a regression approach, open questions and a phased plan, so the owner can correct the direction before any build-out.

## 0. Blocking question: the mechanical hold

`AGENTS.md` and `docs/CAD_WORKFLOW.md` (section 2) state that mechanical work is on HOLD under program decision D-003. `docs/CAD_WORKFLOW.md` also says no CAD application may be used to create geometry, including training or demonstration geometry, and lists "FEA and CAD-based simulation" as HOLD. `planning/CHANGELOG.md` records that D-249 (2026-12-29) lifted the blanket hold for digital and analytical engineering only, and that the repository wording has not yet been updated.

This study uses a **third-party open model, not Kritva robot geometry**, so we read it as a tooling and methodology exercise. That reading is ours and is not confirmed. Until the owner confirms it, this PR is docs only, and Phase 1 onward (section 9) must not start. Question Q1 in section 8 asks for the decision. The brief's task ID, if any, is also unknown: `CONTRIBUTING.md` says work matching no task needs one added first, so the commit uses `Tasks: None (docs: proposal)`.

## 1. Understanding of the objective

**Objective.** Show that mechanical design and engineering analysis for the Kritva Robotics platform can be done with openly licensed models and open-source tools, and leave behind a methodology the community can reuse. The primary deliverable is a reusable, scripted, version-controlled workflow in this repository. A tool comparison report on its own does not meet the brief.

**In scope.** Mechanical CAD (import, inspect, modify, assemble, STEP/STL exchange), mesh generation and validation, static structural FEA, modal analysis, thermal analysis where applicable, and motion or kinematics simulation. Electronics and PCB work (KiCad) is out of scope.

**Completion criteria (from the brief, restated).**

1. A chosen model with a documented and verified licence.
2. An installed, working open-source toolchain.
3. At least one completed structural FEA.
4. All inputs and scripts committed.
5. Another contributor reproduces the results from the documented instructions.
6. Enough version information to compare results after tool upgrades.

**Our interpretation of "complete".** For item 5, we propose CI or a clean container run by someone other than the author, with logs kept. For item 3, "successfully" means the solver converged, the result passes a hand-calculation or analytic sanity check, and mesh convergence is shown. A coloured plot alone does not count, consistent with principle 5 in `docs/CAD_WORKFLOW.md` (a model that renders is not evidence).

## 2. Candidate toolchain and preliminary assessment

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

**Selection criteria** follow the brief, in this order: open licence, Linux support, scripting, inter-tool integration, community and documentation, reproducibility, and robotics suitability. Weights are not proposed yet. `docs/CAD_WORKFLOW.md` section 5 has proposed weights and mandatory pass/fail checks for CAD tools; we suggest reusing that scheme and not inventing a second one (question Q5).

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

**Candidates.** These are candidates only. None is verified to the standard of criterion 1. This session could only read repository pages through a cached web fetch, could not read the LICENSE files or commit hashes, and could not read repositories outside `kritva-mechanical` with the GitHub tool. Phase 0 must verify them from a clone.

| # | Model | URL | Licence seen (unverified) | Notes |
|---|---|---|---|---|
| A | SO-ARM100 / SO-101 low-cost robot arm (TheRobotStudio) | https://github.com/TheRobotStudio/SO-ARM100 | Repository page shows Apache-2.0. Does not say whether it covers CAD. | `STEP/` and `STL/` folders reported. About 6-DOF arm, printed links. Good fit for link/bracket static and modal study. Need to check that the STEP files are the designer's own and whether third-party servo models inside carry other terms. |
| B | Open Dynamic Robot Initiative actuator module and leg | https://github.com/open-dynamic-robot-initiative/open_robot_actuator_hardware | Page shows BSD-3-Clause (Max Planck Gesellschaft and New York University, 2019-2021). No separate CAD licence stated. | Relevant to Kritva's actuator theme. Page lists STL and PDF drawings, and no STEP was seen, which may fail criterion 3. Possibly useful for the kinematics study only. |
| C | One or two alternatives to be chosen in phase 0 | to be found | to be verified | Preferably CERN-OHL, CC-BY or Apache with STEP provided. |

**Recommendation.** Start phase 0 with A as the primary candidate, with B and C as fallbacks. We do not claim A or B passes until the licence files and STEP contents are inspected. Attribution text, the licence and the source commit go in `models/model_sources.yaml`.

**Redistribution policy.** If the licence allows it, commit the unmodified original under `models/original/` with its LICENSE and a NOTICE. If it is unclear, commit only the download URL, commit hash and SHA-256 and let `setup.sh` fetch it. Modified derivatives carry the same licence and a change log.

**Overlap with Kritva's own design.** `docs/CAD_WORKFLOW.md` reserves the licence of Kritva's own CAD files as an open decision. The demonstration uses no Kritva robot geometry, and we suggest saying so in the model README.

## 4. Proposed folder layout

This follows the brief, with the changes noted below. Nothing is created in this PR except this file.

```text
methodology/
  README.md                    this proposal, later the entry point
  toolchain/
    tool_evaluation.md         per-tool assessment, with sources and dates
    tool_versions.yaml         pinned versions, checksums, install method
    installation/              per-OS manual steps, container recipe
  models/
    README.md
    model_sources.yaml         URL, commit, licence, SHA-256, attribution
    original/                  only if redistribution is allowed
  cad/        scripts/         inspect, modify, export STEP/STL
  meshing/    scripts/         Gmsh scripts, mesh quality report
  simulation/
    structural/                decks, materials, loads, expected results
    thermal/                   optional
    dynamics/                  optional, multibody
  workflows/
    setup.sh  run_all.sh  validate.sh  (+ a shared lib.sh)
  regression/
    baseline/                  accepted metrics JSON with tool versions
    tolerances.yaml
    compare.py
  results/                     README only; outputs are generated, git-ignored
  reports/
    methodology_report.md
```

Changes from the brief: a `regression/` folder for section 6 of the brief, and generated outputs are git-ignored, with only small baseline metrics committed. Large binaries (`.frd`, `.msh`, `.FCStd`) stay out of git unless the owner wants an artefact convention (open item in `planning/CHANGELOG.md`, item 6).

## 5. Script plan

All scripts are POSIX shell or Python 3, with `set -euo pipefail`, and print the tool versions they use.

- **`setup.sh`.** Checks the OS, then installs or verifies each tool. Preferred route is a pinned container image (Dockerfile under `toolchain/installation/`) because it is the most reproducible and works on any Linux. Fallback is a documented apt or conda route. Every tool gets a version check against `tool_versions.yaml`. If a tool cannot be installed automatically, the script prints the manual step and fails, it never continues silently. It also fetches the model and checks its SHA-256.
- **`run_all.sh`.** Runs the stages in order: fetch, CAD inspection and modification, mesh, solve, post-process, report. Each stage writes its inputs, outputs and a log into `results/<run-id>/`, with a `run_manifest.json` (tool versions, model commit, parameters, timestamps, OS, host architecture).
- **`validate.sh`.** Checks that the expected outputs exist, that the solver finished without errors, that mesh quality limits hold, that results pass sanity checks (reaction forces equal applied loads, hand-calculation comparison, mesh convergence) and that metrics match the baseline within tolerance. Exit code is 0 only if all pass, non-zero with a clear reason otherwise. Consistent with `AGENTS.md`, an unimplemented stage must fail, never pass.
- **Not done by these scripts:** no sudo without a visible prompt, no downloads from unpinned URLs, no network use after `setup.sh`.

The new scripts would be additional to the repository's `make` gates, which are all NOT_IMPLEMENTED today. Whether to wire `methodology/workflows` into those gates is a question for the owner (Q6).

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
| Large binary results in git | Repository growth | Generated outputs git-ignored, baselines kept small. |

## 8. Open questions for the owner

1. **Hold.** Is a methodology study on a third-party model allowed under D-003 and D-249, or does it need a decision record first? Which wording in `docs/CAD_WORKFLOW.md` should change?
2. **Task and milestone.** Should a `ROB-MECH-NNN` task and milestone be added? We made none, and the changelog needs an entry if so.
3. **Model.** Is the SO-ARM100 family acceptable as the primary model, or does Kritva prefer an actuator or leg model closer to its platform?
4. **Model fallback.** If no suitable model has a clear licence on its CAD files, is a download-only approach acceptable?
5. **Tool scoring.** Reuse the weights and pass/fail checks proposed in `docs/CAD_WORKFLOW.md` section 5?
6. **Gates.** Should `validate.sh` be wired into the `make` gates, and is CI for it wanted (governance files are owner-controlled)?
7. **Execution environment.** Is a container (Docker or Podman) acceptable as the reference install, and what is the reference OS?
8. **Repository visibility.** GitHub reports the repository as public while the README says visibility is undecided. Redistributing third-party model files in a public repository has licence consequences.
9. **Artefact storage.** Where do large results go (Git LFS, releases, none)?
10. **Reviewer.** Who is the independent reviewer for the results (the repository has an open reviewer role)?

## 9. Phased plan

Each phase ends with a review. The next starts only after approval.

| Phase | Content | Exit |
|---|---|---|
| 0. Align and verify (no hold work) | Owner answers section 8. Verify licences of the candidate tools and models from clones. Fill `tool_evaluation.md` and `model_sources.yaml`. | Owner approves model and toolchain. |
| 1. Environment and CAD | Container and `setup.sh`. Fetch, import, inspect, modify, assemble a sub-model. STEP/STL round-trip checks. | `setup.sh` works on a clean machine. |
| 2. Mesh and static FEA | Gmsh mesh with quality report, CalculiX static case, hand-calculation check, mesh convergence, ParaView images. | One structural analysis passes `validate.sh`. |
| 3. Modal, thermal, motion | Modal analysis in CalculiX. Thermal if a case exists. Chrono or FreeCAD kinematics demo. | Each optional study either passes or is recorded as not done. |
| 4. Regression | Baseline metrics, `tolerances.yaml`, `compare.py`, upgrade rehearsal with one tool bumped. | Upgrade test documented. |
| 5. Report and reproduction | `methodology_report.md`, and an independent contributor reproduces from a clean machine. | Completion criteria in section 1 met. |

Phases 1 to 5 are not started and need the owner's go-ahead (section 0).

## 10. What this PR does not do

It does not install tools, download models, create geometry, run any analysis, or change any planning, governance or kritva-program record. No check beyond reading was run on the tools or models; their licences and capabilities above are unverified statements.
