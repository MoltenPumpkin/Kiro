"""
Checks for assignment 026. Run them from the assignment folder:

    python3 -m unittest discover -s tests -v
"""

import unittest

from harness import load_cases, run_case


class Examples(unittest.TestCase):
    """Every case in examples/cases.json."""

    maxDiff = None

    def test_examples(self):
        for case in load_cases():
            with self.subTest(case["name"]):
                self.assertEqual(run_case(case["input"]), case["expected"])


class Bounds(unittest.TestCase):
    def test_levels_stay_between_0_and_4(self):
        import heat
        values = {f"d{i}": v for i, v in enumerate([0, 1, 5, 50, 500, None, -3, 2.5])}
        for scale in ("range", "total", "presence"):
            for goal in (None, 10):
                with self.subTest(scale=scale, goal=goal):
                    levels = heat.heat_levels(values, scale, goal)
                    self.assertEqual(list(levels), list(values))
                    self.assertTrue(all(0 <= n <= 4 for n in levels.values()))


if __name__ == "__main__":
    unittest.main()
