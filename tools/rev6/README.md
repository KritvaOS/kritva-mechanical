# Rev6 CAD build tools

Run from a clean clone after installing the pinned requirements:

```bash
python -m pip install -r tools/rev6/requirements.txt
python tools/rev6/build_all_cad.py
```

The script imports each concept's `model.py` and regenerates STEP/STL exports in that concept's `REV6_DESIGN` folder. It does not change programme registers, task state, electrical board files or approvals.

The `model.py` files and STEP files are the engineering source/neutral exchange pair. STL is a review mesh only. Static CAD envelopes have not been through kinematic, collision, structural, thermal or manufacturing validation.
