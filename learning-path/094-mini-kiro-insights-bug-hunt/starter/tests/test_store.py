"""mini-Kiro's own tests for store.py.   python3 -m unittest discover -s tests"""

import unittest

import db
import store


class Metrics(unittest.TestCase):

    def setUp(self):
        self.con = db.connect(":memory:")
        for name in ("Water", "Steps", "Sleep"):
            store.create_metric(self.con, name)

    def names(self):
        return [metric["name"] for metric in store.list_metrics(self.con)]

    def test_reorder(self):
        store.reorder(self.con, ["Sleep", "Water", "Steps"])
        self.assertEqual(self.names(), ["Sleep", "Water", "Steps"])

    def test_reorder_needs_every_name(self):
        with self.assertRaises(ValueError):
            store.reorder(self.con, ["Sleep", "Water"])

    def test_rename_keeps_entries(self):
        store.log(self.con, "Water", "2026-12-07", "add", 2)
        store.update_metric(self.con, "Water", {"name": "Glasses"})
        self.assertEqual(store.log(self.con, "Glasses", "2026-12-07", "add", 1)["value"], 3)

    def test_log_says_what_was_there_before(self):
        store.log(self.con, "Water", "2026-12-07", "add", 2)
        answer = store.log(self.con, "Water", "2026-12-07", "add", 1)
        self.assertEqual((answer["value"], answer["before"]), (3, 2))


if __name__ == "__main__":
    unittest.main()
