"""
Checks for assignment 017. Run them from the assignment folder:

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


class RoundTrip(unittest.TestCase):
    def test_add_then_subtract_returns_home(self):
        import timemachine
        for n in (1, 30, 365, 1000):
            with self.subTest(n=n):
                there = timemachine.add_days("2024-02-29", n)
                self.assertEqual(timemachine.add_days(there, -n), "2024-02-29")
                self.assertEqual(timemachine.days_between("2024-02-29", there), n)


if __name__ == "__main__":
    unittest.main()
