"""
Checks for assignment 022. Run them from the assignment folder:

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


class Register(unittest.TestCase):
    def test_a_registered_button_works(self):
        import vending
        vending.register("double_sum", lambda values: 2 * sum(values))
        self.assertEqual(vending.combine([1, 2, None], "double_sum"), 6)
        self.assertIn("double_sum", vending.buttons())

    def test_buttons_are_sorted(self):
        import vending
        names = vending.buttons()
        self.assertEqual(names, sorted(names))
        for name in ["average", "count", "latest", "max", "min", "sum"]:
            self.assertIn(name, names)


if __name__ == "__main__":
    unittest.main()
