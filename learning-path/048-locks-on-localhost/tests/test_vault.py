"""
Checks for assignment 048. Run them from the assignment folder:

    python3 -m unittest discover -s tests -v
"""

import unittest

from harness import load_cases, run_case

import vault  # after harness, which finds your code


class Examples(unittest.TestCase):
    """Every case in examples/cases.json."""

    maxDiff = None

    def test_examples(self):
        for case in load_cases():
            with self.subTest(case["name"]):
                self.assertEqual(run_case(case["input"]), case["expected"])


class Lock1(unittest.TestCase):
    def test_listens_on_this_computer_only(self):
        self.assertEqual(vault.ADDRESS, "127.0.0.1")


if __name__ == "__main__":
    unittest.main()
