from decimal import Decimal
from pathlib import Path
import runpy
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "skills"


class ResearchTests(unittest.TestCase):
    def test_published_outcomes(self):
        folder = SKILLS / "experiment-design"
        compare = runpy.run_path(str(folder / "scripts/paired.py"))["compare"]
        result = compare(folder / "examples/boyd.csv")
        self.assertEqual(list(result["differences"].values()), [-6, -5, 2, 7, 0, -24])
        self.assertAlmostEqual(result["mean_delta"], -26/6)
        self.assertEqual(result["two_sided_sign_p"], 1)

    def test_invalid_tolerance_rejected_before_reading(self):
        audit = runpy.run_path(str(SKILLS / "research-evaluation/scripts/audit.py"))["audit"]
        with self.assertRaisesRegex(ValueError, "tolerance"):
            audit(SKILLS, Decimal("-1"))
