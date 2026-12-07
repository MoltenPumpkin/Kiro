"""
Checks for assignment 036. Run them from the assignment folder:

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


class Transaction(unittest.TestCase):
    def test_a_failed_block_is_rolled_back(self):
        import sqlite3
        import bank
        con = sqlite3.connect(":memory:")
        bank.create_tables(con)
        with self.assertRaises(RuntimeError):
            with bank.transaction(con):
                con.execute("INSERT INTO accounts VALUES ('Ghost', 99)")
                raise RuntimeError("boom")
        self.assertEqual(bank.balances(con), [])


if __name__ == "__main__":
    unittest.main()
