# Rev6 CAD build tools

Run from a clean clone after installing the pinned requirements:

```bash
python -m pip install -r tools/rev6/requirements.txt
python tools/rev6/build_all_cad.py
python tools/rev6/update_records.py
```

The script imports each concept's `model.py` and regenerates STEP/STL exports in that concept's `REV6_DESIGN` folder. It does not change programme registers, task state, electrical board files or approvals.

`update_records.py` then rewrites each `PART_REGISTER.csv`, the part list and envelope in `MODEL_CONFIG.json`, and the preview image, so that they match the model. Add concept names to limit it, or `--check` to compare without writing.

The `model.py` files and STEP files are the engineering source/neutral exchange pair. STL is a review mesh only. Static CAD envelopes have not been through kinematic, collision, structural, thermal or manufacturing validation.
