"""
Checks for assignment 030. Run them from the assignment folder:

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


class Keys(unittest.TestCase):
    def test_every_key_is_there(self):
        import oracle
        stats = oracle.overview([], {"kind": "number", "aggregate": "sum", "goal": None},
                                "2026-01-01", "2026-12-31", "2026-12-07")
        self.assertEqual(sorted(stats), sorted([
            "days", "total", "average", "best", "lowest", "done_days", "goal_days",
            "current_streak", "longest_streak", "latest"]))


if __name__ == "__main__":
    unittest.main()
