import contextlib
import io
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/status"))
import gen_intern_matrix as matrix  # noqa: E402


class InternMatrixTest(unittest.TestCase):
    def test_committed_pages_are_current(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = matrix.main(["--check"])
        self.assertEqual(code, 0, out.getvalue())

    def test_who_must_keep_it_current(self):
        ci = {"GITHUB_ACTIONS": "true", "GITHUB_REF": "refs/pull/1/merge", "GITHUB_ACTOR": "Divagar-2006"}
        self.assertFalse(matrix.strict(ROOT, ci))
        self.assertTrue(matrix.strict(ROOT, {**ci, "GITHUB_ACTOR": "dineshannayya"}))
        self.assertTrue(matrix.strict(ROOT, {**ci, "GITHUB_REF": "refs/heads/main"}))

    def test_matrix_has_every_concept_once(self):
        text = matrix.render(ROOT)["feasibility/interns/MATRIX.md"]
        for n in range(1, 7):
            for family in ("DA", "QR"):
                self.assertEqual(text.count(f"\n| {family}-0{n} |"), 1)


if __name__ == "__main__":
    unittest.main()
