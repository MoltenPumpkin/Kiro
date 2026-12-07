"""
Checks for assignment 040. Run them from the assignment folder:

    python3 -m unittest discover -s tests -v
"""

import pathlib
import sqlite3
import tempfile
import unittest

from harness import load_cases, run_case

import storage  # after harness, which finds your code


class Examples(unittest.TestCase):
    """Every case in examples/cases.json."""

    maxDiff = None

    def test_examples(self):
        for case in load_cases():
            with self.subTest(case["name"]):
                self.assertEqual(run_case(case["input"]), case["expected"])


class OnDisk(unittest.TestCase):
    def test_a_real_file_survives_a_restart(self):
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "mini.db"
            con = sqlite3.connect(path)
            storage.set_up(con)
            storage.create_metric(con, "Water")
            storage.log(con, "Water", "2026-12-07", "add", 2)
            con.close()
            con = sqlite3.connect(path)
            storage.set_up(con)
            self.assertEqual(storage.day_value(con, "Water", "2026-12-07"), {"value": 2.0, "entries": 1})
            con.close()

    def test_the_index_is_used(self):
        con = sqlite3.connect(":memory:")
        storage.set_up(con)
        plan = " ".join(row[3] for row in con.execute(
            "EXPLAIN QUERY PLAN SELECT value FROM entries WHERE metric = ? AND date = ?", ("a", "b")))
        self.assertIn("INDEX", plan)


if __name__ == "__main__":
    unittest.main()
