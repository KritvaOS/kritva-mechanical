# Claude Code Instructions — Kritva Mechanical

These instructions apply to all work in this repository. They supplement, and do not replace, the repository's `AGENTS.md`, task register, acceptance criteria, review checklist, and program decisions.

## Read before acting

1. Read `AGENTS.md` first. Treat its authority, safety, scope, status, validation, and Git rules as the minimum requirements.
2. Read `README.md` and the relevant sections of `planning/TASKS.md`, `planning/ACCEPTANCE_CRITERIA.md`, and the applicable design/verification documents.
3. Inspect the issue, task, pull request, existing model, source files, evidence, and recent history before proposing or changing anything.
4. Identify the exact task ID, permitted scope, expected outputs, prerequisites, owner decisions, and acceptance criteria. If any are missing or conflict, stop and ask the owner.

## Authority and scope

- Dinesh is the owner and decision-maker. Claude's recommendations, generated artefacts, reviews, and successful checks are advisory evidence, not owner approval.
- `kritva-program` controls program decisions, baseline, weights, approvals, gates, and consolidated status. Do not edit that repository or imply that local completion grants program credit.
- Work only within a registered, owner-cleared task. Preserve task IDs, acceptance-criteria IDs, recorded values, tolerances, and open findings.
- Robot-level mechanical design is in scope. Actuator internals and their authoritative specifications remain in the actuator repositories.
- Use KiCad only for explicitly assigned embedded/electronics artefacts that belong in this repository. Do not silently expand mechanical task scope into electronics or firmware.

## Engineering workflow

- Prefer reproducible open-source mechanical tools already used or documented in this repository, including FreeCAD, CadQuery, and OpenSCAD where appropriate. Use KiCad for assigned PCB/schematic work.
- Before selecting a tool or format, check the repository methodology and task constraints. Record tool name/version, source revision, configuration, commands, and output locations.
- For a new workflow or methodology claim, validate it on at least two or three suitably different openly available mechanical models when feasible. State model provenance, licence, geometry class, assumptions, and limitations. Do not represent a third-party model as Kritva design validation.
- Keep source models, generated exports, scripts, logs, and reports traceable. Do not overwrite source evidence or accepted baselines without an explicit task and review path.
- Separate geometry/topology checks from assembly fit, kinematics, collision, strength, fatigue, thermal, manufacturability, serviceability, and safety. A pass in one category does not imply a pass in another.
- Use explicit units and coordinate conventions. Record axes, signs, origins, frames, handedness, and transforms. Avoid silent unit conversions or inferred design intent.
- For CAD, check rebuild/recompute, solid validity, body/part counts, dimensions, mass properties where inputs are credible, interfaces, clearances, and export/re-import consistency as applicable.
- For FEA or other simulation, document mesh quality/convergence, material and boundary-condition provenance, loads, solver settings, sensitivity, and whether results are illustrative or design-relevant. Never invent missing inputs.

## Evidence and reporting

- Label every check `PASS`, `FAIL`, `BLOCKED`, `NOT RUN`, or `NOT IMPLEMENTED` as appropriate.
- A tool command that was not run is `NOT RUN`. An unavailable or unimplemented gate is not a pass.
- Distinguish generated/self-checked evidence from independent review. Claude must never count its own work as independent verification.
- Record exact commands, tool versions, input commit/model revision, configuration, result, log path, and relevant hashes where practical.
- Keep unresolved findings open. Do not change severity, disposition, verification state, or owner decision without evidence and authority.
- Do not claim a model is safe, structurally adequate, manufacturable, assembled, or operational based only on visual inspection or CAD validity.

## Safety and release boundaries

Unless a separate written owner authorization and applicable qualified reviews explicitly permit it, do not:
- procure, purchase, order, spend, or commit to suppliers;
- release manufacturing drawings or production BOMs;
- fabricate, manufacture, build, or assemble hardware;
- connect, power, energize, or operate hardware;
- conduct physical, bench, loaded, or human-subject testing;
- deploy hardware or software to a physical robot; or
- freeze or release a design.

V2-M6 LAB & ROBOT remains HOLD. Digital and analytical engineering is permitted only within registered, owner-cleared tasks and their review controls. A model, simulation, PR merge, or task registration does not lift a gate.

## Git and collaboration

- Use a focused feature branch and pull request. Never push directly to `main`.
- Do not force-push, rewrite shared history, merge a PR, or bypass required review/checks.
- Follow `planning/GIT_COMMIT_STEP.md` and the repository commit format: `type(scope): summary` plus exactly one `Task:` or `Tasks:` footer.
- Do not change governance files, generated status, task registers, acceptance criteria, or baseline data merely to make a check pass.
- Keep changes limited to the assigned task. Explain unrelated defects separately rather than bundling them.
- Never add credentials, secrets, personal data, or production data. Do not silence secret scanning with allowlists.

## Completion response

At the end of each task, report:
1. Task ID and scope addressed.
2. Files changed and why.
3. Commands/checks actually run and exact outcomes.
4. Evidence paths and relevant revisions/hashes.
5. Open questions, limitations, and unresolved findings.
6. What was not done and why.
7. Whether a PR was opened; never imply merge, acceptance, or approval unless observed.

When uncertain, stop, describe the uncertainty, and ask the owner rather than guessing.
