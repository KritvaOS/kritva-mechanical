# Engineering Review and Evidence Rules

Apply these rules to pull-request reviews, defect triage, verification reports, and task status updates.

## Review method

1. Read the task, acceptance criteria, applicable owner/program decisions, existing findings, and repository instructions.
2. Fetch and inspect the actual diff and changed files. Review the current PR head, not a stale local or previously reviewed revision.
3. Check whether the change stays within task scope and preserves traceability, interfaces, units, coordinate conventions, and prior decisions.
4. Re-run relevant checks where possible. Distinguish contributor-provided results from independently reproduced results.
5. Report findings with severity, evidence, affected file/line or model feature, impact, and a concrete resolution or owner decision needed.

## Evidence quality

- A passing script proves only the property that script checks. Inspect its implementation and inputs before relying on its result.
- Distinguish source validation, export validation, visual inspection, geometric checks, simulation, calculation, independent review, and physical test evidence.
- Record exact revision/SHA, command, tool version, configuration, result, and log/evidence path.
- Check that test coverage matches the claim. Do not generalise from one model or one configuration without justification.
- Treat self-authored code, models, reports, and checks as contributor evidence, not independent verification.
- A PR merge or green CI status is not design acceptance. `mergeable` is not the same as approved or ready to merge.

## Finding disposition

- Keep unresolved findings open and preserve their identifiers and history.
- Do not downgrade severity, mark a finding fixed/verified, waive a criterion, or close an issue without the required evidence and authority.
- Critical and High findings require qualified independent review before they can be marked Verified, where the project acceptance controls require it.
- Separate a digital correction from the underlying design finding. For example, a coordinate/register correction does not close a mounting, load-path, interference, or structural finding.
- If evidence is incomplete, say `BLOCKED` or `NOT RUN`; do not infer a pass.

## Review outcome format

Summarise:
- recommendation: approve scoped change / request changes / needs owner decision;
- exact PR head SHA reviewed;
- scope and files examined;
- validation results and what each result proves;
- material findings, severity, and whether they remain open;
- missing inputs and unrun checks;
- independent-review status;
- explicit boundaries: no procurement, fabrication, assembly, energisation, physical testing, or design release unless separately authorised.

A review is advisory unless submitted through the authorised GitHub review workflow. Do not claim that a GitHub review, approval, comment, or merge occurred unless the tool confirms it.
