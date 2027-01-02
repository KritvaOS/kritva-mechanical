import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "governance"))
import check_intern_folders as ci  # noqa: E402

CONFIG = json.loads((ROOT / ".github" / "intern-folders.json").read_text(encoding="utf-8"))


class InternFolders(unittest.TestCase):
    def test_own_folder_and_concept_allowed(self):
        paths = ["feasibility/interns/INTERN-02/OPEN_ITEMS.md", "feasibility/concepts/QR-05/README.md"]
        self.assertEqual(ci.violations(CONFIG, "divagar-2006", paths), [])

    def test_other_intern_blocked(self):
        paths = ["feasibility/interns/INTERN-01/OPEN_ITEMS.md", "feasibility/concepts/DA-01/README.md",
                 "feasibility/interns/STATUS.md"]
        self.assertEqual(ci.violations(CONFIG, "Divagar-2006", paths), paths)

    def test_unknown_account_blocked_in_guarded_paths_only(self):
        paths = ["feasibility/interns/INTERN-03/WEEKLY_STATUS.md", "docs/x.md"]
        self.assertEqual(ci.violations(CONFIG, "someone", paths), paths[:1])

    def test_generated_pages_are_owner_only(self):
        paths = ["feasibility/interns/MATRIX.md", "feasibility/interns/github-records.json",
                 "feasibility/interns/INTERN-02/STATUS.md"]
        self.assertEqual(ci.violations(CONFIG, "Divagar-2006", paths), paths)
        self.assertEqual(ci.violations(CONFIG, "dineshannayya", paths), [])

    def test_owner_allowed(self):
        self.assertEqual(ci.violations(CONFIG, "dineshannayya", ["feasibility/interns/INTERN-03/x.md"]), [])


if __name__ == "__main__":
    unittest.main()
