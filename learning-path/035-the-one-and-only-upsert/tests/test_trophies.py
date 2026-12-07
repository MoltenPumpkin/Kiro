"""
Checks for assignment 035. Run them from the assignment folder:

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


class OneStatement(unittest.TestCase):
    def test_upserts_use_on_conflict(self):
        import inspect
        import trophies
        for function in (trophies.set_count, trophies.add_to):
            with self.subTest(function.__name__):
                self.assertIn("ON CONFLICT", inspect.getsource(function).upper())


if __name__ == "__main__":
    unittest.main()
