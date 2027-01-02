# Validation logs

**NOT FOR FABRICATION, POWER-UP OR CONNECTION.** The plots here are for review only.

- `COMMAND_INDEX.txt`: every logged command with its exit code and finish time.
- `00_inventory.txt`: SHA-256 of every submitted file under `repo/`.
- `03`, `06` and `09`: tool versions. The installation and build logs (`01`, `02`, `04`, `05`, `07`, `08a` and `08`) are not published.
- `10` to `15`: mechanical checks.
- `20` to `22`: board, power budget and channel checks.
- `30` to `36`: KiCad DRC, its comparison with the script, and plots.
- `drc/`: native KiCad reports.
- `data/`: measurements that the scripts produced.
- `plots/`: KiCad layer plots. The margin and the red warning line were added afterward.
- `scripts/`: the check scripts. `run.sh` writes the logs.

In the logs and scripts, three workspace paths were replaced before publication:

- `<CHECKOUT>`: a clean checkout of the assessed commit.
- `<WORK>`: the validation workspace. DRC ran on copies in its `scratch/` folder.
- `<TOOLS>`: downloaded and built tools.

Put your own paths in their place before you run `scripts/fc_step.py` or `scripts/run.sh`. The other scripts take paths as arguments.

`SHA256SUMS.txt`, one level up, lists the hash of every published evidence file. `REDACTIONS.md` lists the original hashes, what was changed and what was left out.
