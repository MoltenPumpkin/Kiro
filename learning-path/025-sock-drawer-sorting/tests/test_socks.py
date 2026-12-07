"""
Checks for assignment 025. Run them from the assignment folder:

    python3 -m unittest discover -s tests -v

This is a Refactor assignment: these checks pass before you start. Keep them
passing after every change.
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


class PlainDicts(unittest.TestCase):
    def test_results_are_plain_dicts(self):
        import socks
        sock_list = [{"name": "a", "color": "red", "size": "M"}]
        self.assertIs(type(socks.group_by_color(sock_list)), dict)
        self.assertIs(type(socks.count_by_size(sock_list)), dict)
        self.assertIs(type(socks.entries_by_day([{"date": "2026-12-01", "value": 1}])), dict)


if __name__ == "__main__":
    unittest.main()
