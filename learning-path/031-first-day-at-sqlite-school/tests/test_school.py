"""
Checks for assignment 031. Run them from the assignment folder:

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


class SavedToDisk(unittest.TestCase):
    def test_data_survives_a_new_connection(self):
        import sqlite3
        import tempfile
        import pathlib
        import school
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "school.db"
            con = sqlite3.connect(path)
            school.create_tables(con)
            school.enroll(con, "Ada", 7)
            con.close()
            con = sqlite3.connect(path)
            self.assertEqual(school.count_students(con), 1)
            con.close()


if __name__ == "__main__":
    unittest.main()
