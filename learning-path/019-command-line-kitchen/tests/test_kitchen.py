"""
Checks for assignment 019. Run them from the assignment folder:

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


class Parser(unittest.TestCase):
    def test_parsed_values(self):
        import kitchen
        args = kitchen.build_parser().parse_args(["order", "tea", "cake", "--table", "7"])
        self.assertEqual(args.command, "order")
        self.assertEqual(args.dishes, ["tea", "cake"])
        self.assertEqual(args.table, 7)


if __name__ == "__main__":
    unittest.main()
