"""
Checks for assignment 016. Run them from the assignment folder:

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


class DoesNotChangeTheList(unittest.TestCase):
    def test_original_order_is_kept(self):
        import snack_sort
        snacks = [dict(s) for s in snack_sort.SNACKS]
        before = [s["name"] for s in snacks]
        snack_sort.by_price(snacks)
        snack_sort.by_name(snacks)
        snack_sort.top(snacks)
        self.assertEqual([s["name"] for s in snacks], before)


if __name__ == "__main__":
    unittest.main()
