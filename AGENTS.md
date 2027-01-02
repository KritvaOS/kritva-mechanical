# Kritva Mechanical Agent Instructions

These instructions apply to the `kritva-mechanical` repository: robot-level mechanical planning and, later, design for the Kritva robot. Actuator internals live in the actuator repositories; decisions, baseline, approvals and gates live in `kritva-program`. This file is PROPOSED until the owner adopts it, and it follows the kritva-program agent instructions where they overlap.

## Authority

- Dinesh (owner and Security Owner) decides. Advice from agents or other AI tools, including external reviews, is advisory only.
- `kritva-program` is the single authority for decisions, the baseline, approvals, gates and consolidated status. This repository reports facts; a report, a merge or a registration gives no credit.
- Planning documents here are working baselines. Material changes are recorded in `planning/CHANGELOG.md`, which is append only.

## What agents must not change without an owner decision

- Any file in `kritva-program`, including its baseline, approvals, gate records, workstream registry and source manifest. Proposals go in this repository (see `planning/REGISTRATION_PROPOSAL.md`); the owner makes the program change.
- The staged mechanical restrictions in kritva-program D-003 as clarified by D-249 and D-255. Robot-level CAD/assemblies, CAD-derived analysis, structural calculations, FEA/modal simulation, design-review drawings and draft BOMs may proceed only under registered, owner-cleared tasks and their acceptance/review controls. Do not release manufacturing drawings, place orders, spend, fabricate, build or assemble prototypes, connect or energize hardware, conduct physical/loaded tests, deploy or freeze a design without separate written owner authorization and applicable qualified reviews. V2-M6 LAB & ROBOT remains HOLD. The D-052 actuator scope remains separately governed.
- Open safety gates, task IDs (never renumber or reuse), acceptance criteria IDs, and any recorded reference value or tolerance (a re-baseline needs a decision reference and a changelog entry).
- Governance files: `AGENTS.md`, `SECURITY.md`, `CONTRIBUTING.md`, `LICENSE`, `.github/` (workflows, `CODEOWNERS`, the pull request template), `.gitleaks.toml`, `scripts/security/` and `scripts/status/status.schema.json` (vendored copies; see their PROVENANCE.md files), `Makefile` and `scripts/gate.sh`. Do not edit them to make a check pass.
- The generated `status/status.json`, once it exists. Regenerate it with `scripts/status/gen_status.py --write` in its own commit after the register commit; never edit it by hand. Do not edit the vendored schema in `scripts/status/`.

## Status semantics

- Execution, review, acceptance and git state are separate fields in `planning/TASKS.md`. IMPLEMENTED means a document or artefact exists and is not accepted. Do not mark a task COMPLETE without the review its acceptance criteria require.
- Mark values that come from another repository with their owner, revision and maturity. A preliminary value is never presented as verified.
- Claude and other agents cannot read GitHub rulesets or settings; do not record them as verified.

## Validation before a pull request

The `commit-message-check` and `secret-scan` workflows run on pushes and pull requests. The standard `make` gates exist but are all NOT_IMPLEMENTED and fail, so check the rest by hand and say so in the pull request. `make test-tools` runs the unit tests for the tooling only. Run `python3 -m unittest discover -s tests` for the commit-format tests:

- Every local link in the changed Markdown files resolves.
- Task IDs and acceptance criteria IDs are unique, and every task has criteria.
- `README.md` passes the program's `check_readme.py` when it changed.
- No secrets, credentials, personal data or production data are in the change.

An unimplemented gate must say `NOT_IMPLEMENTED` and fail (`scripts/gate.sh` exits 3), never 0. Do not claim a check passed unless you ran it.

## Secrets and data

- Never commit credentials, tokens, private keys, production data or personal data. Use obviously fake values in examples and mark them as such.
- If a secret is committed by mistake, tell the Security Owner (Dinesh) at once. Removing it in a later commit does not make it safe; it must be revoked or rotated.
- The `secret-scan` workflow (gitleaks) runs on every push and pull request. Do not add allowlist entries to silence it; propose them to the owner with the reason.

## Commits and pull requests

- Work on a branch and open a pull request. Do not push to `main`. Do not force-push shared branches or rewrite history without the owner's explicit approval.
- Commit format (program decision D-053): `type(scope): summary`, at most 90 characters, with exactly one `Task:` or `Tasks:` footer. `Tasks: None (reason)` is allowed only on docs or chore commits. See `planning/GIT_COMMIT_STEP.md`.
- Do not add `Claude-Session:` or session-URL trailers to commit messages or pull request descriptions. A `Co-Authored-By:` line is allowed.
- Merge method is a merge commit. With a single owner an author cannot self-approve; the owner merges.
- Pull requests use `.github/PULL_REQUEST_TEMPLATE.md`.

## When unsure

Say what you do not know and ask the owner. Do not invent evidence, test results, hardware behaviour, material or load values, or approvals.
