"""
Checks for assignment 037. Run them from the assignment folder:

    python3 -m unittest discover -s tests -v
"""

import sqlite3
import unittest

from harness import load_cases, run_case

import migrate  # after harness, which finds your code


class Examples(unittest.TestCase):
    """Every case in examples/cases.json. Each starts from an OLD database."""

    maxDiff = None

    def test_examples(self):
        for case in load_cases():
            with self.subTest(case["name"]):
                self.assertEqual(run_case(case["input"]), case["expected"])


class BrandNew(unittest.TestCase):
    def test_a_new_database_needs_no_upgrade(self):
        con = sqlite3.connect(":memory:")
        migrate.create_new_layout(con)
        self.assertEqual(migrate.tables(con), ["notes", "tags"])
        self.assertEqual(migrate.upgrade(con), [])
        self.assertEqual(migrate.columns(con, "notes"), ["id", "text", "pinned", "created"])


if __name__ == "__main__":
    unittest.main()
