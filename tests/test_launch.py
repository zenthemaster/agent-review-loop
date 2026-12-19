import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AREA = (ROOT / "examples/AREA.checkout.md").read_text("utf-8")

FIX = ("FINDING_TEXT_AND_STEPS=B1 payment-retry: press Pay twice", "BASE=main", "REPORT_FILE=report.md")
REVIEW = (
    "PROJECT=Example shop",
    "PATHS=shop/checkout",
    "BASE=main",
    "ANGLE=c",
    "ROLE=shopper",
    "PRIOR_OPEN_ITEMS=B1: press Pay twice",
    "OUT_FILE=review.md",
    "OUT_OF_SCOPE_LIST=colours",
)


class Launch(unittest.TestCase):
    def launch(self, kind, area, *values):
        with tempfile.TemporaryDirectory() as d:
            area_file, out = Path(d) / "AREA.md", Path(d) / "prompt.md"
            area_file.write_text(area, "utf-8")
            cmd = [sys.executable, str(ROOT / "launch.py"), kind, str(area_file), str(out), *values]
            r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
            return r, out.read_text("utf-8") if out.exists() else None

    def refused(self, reason, *args):
        r, prompt = self.launch(*args)
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        self.assertIn(reason, r.stderr)
        self.assertIsNone(prompt)

    def test_writes_a_complete_fix_prompt(self):
        r, prompt = self.launch("fix", AREA, *FIX)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("press Pay twice", prompt)
        for slot in ("AREA_NAME", "AREA_FILE", "SAFETY_RULES", "TEST_CMD", "REPORT_FILE", "INBOX_FILE"):
            self.assertNotIn(slot, prompt)

    def test_writes_a_complete_review_prompt(self):
        r, prompt = self.launch("review", AREA, *REVIEW)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("about 40 orders per week", prompt)
        self.assertIn("charged twice", prompt)
        self.assertIn("the delivery fee shown must equal", prompt)
        for slot in ("REPORTED_LIST", "BAR_EXTRA_LINES", "OUT_FILE", "REAL_SIZE", "PATHS", "REVISION"):
            self.assertNotIn(slot, prompt)

    def test_refuses_after_three_rounds(self):
        self.refused("3 rounds reached", "fix", AREA.replace("ROUNDS: 1 of 3", "ROUNDS: 3 of 3"), *FIX)

    def test_refuses_a_third_patch_on_one_weak_part(self):
        self.refused("redesign, not fix", "fix", AREA.replace("patches=1", "patches=2"), *FIX)

    def test_refuses_a_second_redesign(self):
        area = AREA.replace("redesigns=0", "redesigns=1")
        self.refused("already had its one redesign", "redesign", area, "WEAK_PART=payment-retry")

    def test_refuses_an_empty_field(self):
        area = AREA.replace("REAL_SIZE: about 40 orders per week, 2 staff, 1 server", "REAL_SIZE:")
        self.refused("REAL_SIZE is empty", "fix", area, *FIX)

    def test_refuses_promises_without_evidence(self):
        self.refused("each with EVIDENCE", "fix", AREA.replace("| EVIDENCE:", "|"), *FIX)

    def test_refuses_missing_values(self):
        self.refused("missing values", "fix", AREA)


if __name__ == "__main__":
    unittest.main()
