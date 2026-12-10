# Q3 Cross-Skill Catalog Tests

These tests exercise Kritva-owned catalog/schema metadata and inert synthetic
fixture descriptors only. They do not execute upstream skill code or validate
engineering methods, designs, geometry, calculations, drawings or safety.

## Prerequisites

Use the approved Q2 qualification environment recorded in
[TOOLCHAIN.md](../../qualification/TOOLCHAIN.md): Python 3.13.x and
`jsonschema==4.26.0`, with dependencies pre-provisioned before test execution.
The test harness does not install packages and must not access the network.

## Run

From the repository root:

```sh
python -m unittest discover -s engineering/contracts/tests -v
```

The suite checks Draft 2020-12 schema validity, canonical catalog conformance,
nine-contract coverage, source provenance shape, fail-closed state/guard
invariants, nine positive metadata descriptors and eight schema-rejected
negative mutations.

A pass is software-contract evidence only. It is not upstream-skill
qualification, engineering evidence, safety evidence or authorization under
D-003/D-052. Record the exact environment, command, output and SHA-256 hashes
in a reviewed Q3 evidence record after an operator executes the tests.
