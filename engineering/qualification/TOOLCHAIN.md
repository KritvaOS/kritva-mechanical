# Approved software schema-validation toolchain

**Status:** Owner-approved for D-223 software-only qualification on 2026-12-09.

## Scope

This toolchain validates the structure of Kritva-owned JSON Schema contracts and
synthetic request/result fixtures. It does not execute upstream engineering skills,
perform mechanical calculations, establish method validity, or create engineering
or safety evidence.

## Pinned validator

- Runtime: Python 3.13.x (record the exact patch version in each qualification run).
- Package: `jsonschema==4.26.0`.
- Schema dialect: JSON Schema Draft 2020-12.
- Validator API: `Draft202012Validator.check_schema` and
  `Draft202012Validator.iter_errors`.

The package version is checked by the test suite. A different version is a
toolchain mismatch and must fail closed pending Owner review.

## Execution

Run from the repository root in a controlled environment where the approved
package is already provisioned:

```bash
python3 -m unittest discover \
  -s engineering/adapters/machine-element-sizing/tests -v
```

The test harness must not install packages, access the network, invoke upstream
skill code, execute shell commands from test data, or read/write outside its
repository fixtures and test temporary directories. Do not add an installation
step to the qualification test command.

## Required checks

1. Validate both machine-element-sizing schemas against the Draft 2020-12
   meta-schema.
2. Validate the positive synthetic request and mock-result fixtures.
3. Confirm every existing negative request fixture is rejected by the request
   schema.
4. Mutate each protected result field and confirm the result schema rejects
   engineering execution/evidence claims.
5. Capture the exact Python and jsonschema versions, test command, exit code,
   schema/fixture/test hashes and logs in the qualification run package.

A successful result is `SOFTWARE_TEST_PASS` only. It is not an engineering
`PASS`, design approval, safety finding, task acceptance, or release approval.
