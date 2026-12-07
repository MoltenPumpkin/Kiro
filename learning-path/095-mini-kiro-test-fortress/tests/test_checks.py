"""
The checks for assignment 095: they run your own tests, your linter and
read your workflow. Run them from the assignment folder:

    python3 -m unittest discover -s tests -v

They take a few minutes: each planted bug runs your suites again.
"""

import unittest

from harness import load_cases, run_case


class Examples(unittest.TestCase):
    # (each case runs your project's own tests, so this is slow)
    """Every case in examples/cases.json."""

    maxDiff = None

    def test_examples(self):
        for case in load_cases():
            with self.subTest(case["name"]):
                self.assertEqual(run_case(case["input"]), case["expected"])


if __name__ == "__main__":
    unittest.main()
