"""
The Python checks for assignment 093 (the API cases). Run them from the
assignment folder:

    python3 -m unittest discover -s tests -v

The page cases run with Vitest:  cd starter && npm test
"""

import unittest

from harness import load_cases, run_case


class Examples(unittest.TestCase):
    """Every API case in examples/cases.json."""

    maxDiff = None

    def test_examples(self):
        for case in load_cases():
            with self.subTest(case["name"]):
                self.assertEqual(run_case(case["input"]), case["expected"])


if __name__ == "__main__":
    unittest.main()
