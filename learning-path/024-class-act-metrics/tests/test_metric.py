"""
Checks for assignment 024. Run them from the assignment folder:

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


class Attributes(unittest.TestCase):
    def test_attributes_are_stored(self):
        from metric import Metric
        m = Metric("  Steps ", kind="count", unit="steps", goal=8000)
        self.assertEqual((m.name, m.kind, m.unit, m.goal), ("steps", "count", "steps", 8000))

    def test_defaults(self):
        from metric import Metric
        m = Metric("mood")
        self.assertEqual((m.kind, m.unit, m.goal), ("number", "", None))


if __name__ == "__main__":
    unittest.main()
