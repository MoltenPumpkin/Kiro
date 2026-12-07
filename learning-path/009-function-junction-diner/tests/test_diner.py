"""
Checks for assignment 009. Run them from the assignment folder:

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


class ReturnNotPrint(unittest.TestCase):
    def test_functions_return_values(self):
        import diner
        self.assertIsInstance(diner.price_of("coffee"), float)
        self.assertIsInstance(diner.receipt_line("coffee", 1), str)


if __name__ == "__main__":
    unittest.main()
