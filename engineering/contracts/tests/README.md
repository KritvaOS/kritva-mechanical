# Q3 static contract metadata tests

Run from the repository root in the approved pre-provisioned qualification
environment:

```sh
python -m unittest discover -s engineering/contracts/tests -v
```

Requirements: Python 3.13.x and `jsonschema==4.26.0`, already installed by
the environment administrator. The test harness does not install packages,
access the network, import upstream code, or invoke CAD/FEA/solver/OCR tools.

The tests validate the catalog schema (Draft 2020-12), the nine expected
contract identities, pinned provenance, metadata-only fixture labeling,
no-execution invariants, and fail-closed rejection of malformed or altered
metadata. A passing test is software-contract evidence only. It is not
engineering evidence, a mechanical result, or authorization to use any skill.

Do not add dimensions, geometry, loads, materials, tolerances, drawings,
mechanism coordinates, Kritva design data, or real engineering values to
fixtures. Keep any future negative test inert: mutate JSON objects in memory;
never attempt an upstream import, subprocess, network call, or engineering tool
invocation.
