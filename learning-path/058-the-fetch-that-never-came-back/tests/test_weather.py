"""
Checks for assignment 058. They open your page in Chromium with Playwright
(see assignment 57) and answer its requests with a fake weather API.
Run them from the assignment folder:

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


if __name__ == "__main__":
    unittest.main()
