"""
Checks for assignment 021. Run them from the assignment folder:

    python3 -m unittest discover -s tests -v

They run YOUR tests (starter/test_flight.py) against the real flight.py and
against ten broken copies in tests/mutants/.
"""

import unittest

from harness import load_cases, run_case


class Examples(unittest.TestCase):
    """Every case in examples/cases.json."""

    maxDiff = None

    def test_examples(self):
        for case in load_cases():
            with self.subTest(case["name"], note=case.get("note")):
                self.assertEqual(run_case(case["input"]), case["expected"])


if __name__ == "__main__":
    unittest.main()
