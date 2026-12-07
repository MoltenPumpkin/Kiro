"""
Checks for assignment 013. Run them from the assignment folder:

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


class Messages(unittest.TestCase):
    def test_error_messages(self):
        import expedition
        with self.assertRaisesRegex(ValueError, "'twelve' is not a whole number"):
            expedition.parse_steps(" twelve ")
        with self.assertRaisesRegex(ValueError, "steps can't be negative"):
            expedition.parse_steps("-5")


if __name__ == "__main__":
    unittest.main()
