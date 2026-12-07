"""
Checks for assignment 001. Run them from the assignment folder:

    python3 -m unittest discover -s tests -v
"""

import unittest

from harness import run

EXPECTED = [
    "Squeak! I'm Hammy, your habit hamster.",
    "Today we start tracking habits together.",
    "Let's go!",
]


class HamsterTests(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        self.result = run({"run": "hamster.py"})
        self.lines = self.result["stdout"].splitlines()

    def test_runs_without_errors(self):
        self.assertEqual(self.result["exit"], 0, self.result.get("error"))

    def test_first_three_lines(self):
        self.assertEqual(self.lines[:3], EXPECTED)

    def test_your_own_fourth_line(self):
        self.assertGreaterEqual(len(self.lines), 4, "Add a fourth print line (TODO 3).")
        self.assertNotEqual(self.lines[3].strip(), "", "The fourth line is empty.")


if __name__ == "__main__":
    unittest.main()
