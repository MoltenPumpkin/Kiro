"""
Checks for assignment 010. Run them from the assignment folder:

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


class BarShape(unittest.TestCase):
    def test_bar_is_always_width_plus_brackets(self):
        import hamster_hq
        for done in range(0, 50, 3):
            with self.subTest(done=done):
                self.assertEqual(len(hamster_hq.progress_bar(done, 20)), 12)


if __name__ == "__main__":
    unittest.main()
