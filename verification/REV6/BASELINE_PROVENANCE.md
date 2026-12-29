# Rev6 baseline provenance

Status: preliminary, unvalidated baseline. NOT FOR FABRICATION, POWER-UP OR CONNECTION.

## Design package

- Author: AmDeep, pull request 93, commit `49410b311dd649aa4e492cb49c2a9a9ce9085832`, 25 December 2026.
- Repackaged by: dineshannayya, pull request 95, commit `bbdd5d5a00cecaea3620e51b7b7da0957f25029d`, 27 December 2026.
- Cleanup: 85 files moved to their repository paths, 29 CSV files set to Unix line endings, and 8 packaging files removed. No CAD or PCB design content changed. Seven Markdown files then had a status note added at the top.

## Commits

- Original assessed commit: `bbdd5d5a00cecaea3620e51b7b7da0957f25029d`
- Cleaned candidate commit and final merged commit: recorded in issue 96, because a commit cannot contain its own SHA.

## Validation

- Assignment: comment on pull request 95, 27 December 2026, posted from the dineshannayya account.
- Findings report, 27 December 2026: prepared by Claude.
- Technical validation, 28 December 2026: performed by Claude.
- Consolidated report, 29 December 2026: compiled by Claude.
- Independence: none. The same agent prepared the findings and performed the validation. No qualified person has verified them.
- Qualified independent electrical reviewer: not named. Independent mechanical reviewer: not named.
- Tools: CadQuery 2.8.0, FreeCAD 26.3.0, KiCad 10.0.9 (built from source), Python 3.13.18. See `TOOLCHAIN_VERSIONS.txt`.
- Commands and exit codes: `logs/COMMAND_INDEX.txt`.

## Results

- Findings: 33. By type: 22 confirmed design defects, 1 suspected defect, 6 confirmed missing inputs and 4 validation limitations.
- By evidence: 31 reproduced, 1 partly reproduced (REV6-B-05) and 1 historical and closed (REV6-V-01).
- Mechanical checks: 37 PASS, 23 FAIL, 28 BLOCKED, 4 NOT RUN.
- Electrical checks: 9 PASS, 12 FAIL, 7 BLOCKED, 2 NOT RUN.
- Not done: CAD rebuild, ERC, Gerber and CAM output, and motion, strength, thermal and EMC checks.

## Evidence

- `REDACTIONS.md` records what differs from the original archive, with the original hashes.
- `SHA256SUMS.txt` covers the published evidence files.
- `logs/00_inventory.txt` lists the 85 files as assessed. Its hashes for the 29 CSV files are for Windows line endings and do not match the cleaned files.
- The evidence is not claimed to be fully reproducible. Parts of the KiCad build were set up by hand, and seven installation and build logs are not published.
