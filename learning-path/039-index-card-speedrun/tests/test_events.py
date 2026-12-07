"""
Checks for assignment 039. Run them from the assignment folder:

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


class IndexNames(unittest.TestCase):
    def test_both_indexes_exist(self):
        import sqlite3
        import events
        con = sqlite3.connect(":memory:")
        events.create_tables(con)
        events.add_indexes(con)
        names = [row[0] for row in con.execute("SELECT name FROM sqlite_master WHERE type = 'index'")]
        self.assertIn("events_by_kind_day", names)
        self.assertIn("events_by_source", names)


if __name__ == "__main__":
    unittest.main()
