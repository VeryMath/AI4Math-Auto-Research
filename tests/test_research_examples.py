from decimal import Decimal
from math import factorial
from pathlib import Path
import runpy
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "skills"


class ResearchTests(unittest.TestCase):
    def test_g3_cycles_and_g2_obstruction(self):
        count = runpy.run_path(str(SKILLS / "proof-blueprint-review/scripts/bipartite.py"))["cycle_counts"]
        for r in range(2, 5):
            for s in range(2, 5):
                row = count(r, s)
                expected = factorial(r-1) * factorial(s) // 2 if r == s else 0
                self.assertEqual(expected, row["undirected_cycles"])
                if row["first"]:
                    self.assertEqual(list(range(r+s)), sorted(row["first"][:-1]))
                    self.assertEqual(row["first"][0], row["first"][-1])
        # K₂,₃ 删去任意顶点后，每一部仍有顶点。两点距离至多为二。
        for removed in range(5):
            left, right = {0, 1} - {removed}, {2, 3, 4} - {removed}
            self.assertTrue(left and right)
            self.assertEqual(4, len(left | right))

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
