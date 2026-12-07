"""Tests for the entries and the CSV export (100).   python3 -m unittest discover -s tests"""

import csv
import io
import unittest

import db
import store


class Entries(unittest.TestCase):

    def setUp(self):
        self.con = db.connect(":memory:")
        store.create_metric(self.con, "Water")
        store.create_metric(self.con, "Deep sleep", "number")
        store.log(self.con, "Water", "2026-12-06", "add", 1)
        store.log(self.con, "Water", "2026-12-07", "add", 2)
        store.log(self.con, "Deep sleep", "2026-12-07", "set", 7.5)

    def test_newest_first(self):
        found = [(e["metric"], e["date"]) for e in store.list_entries(self.con)]
        self.assertEqual(found, [("Deep sleep", "2026-12-07"), ("Water", "2026-12-07"), ("Water", "2026-12-06")])

    def test_filters(self):
        self.assertEqual(len(store.list_entries(self.con, "Water")), 2)
        self.assertEqual(len(store.list_entries(self.con, None, "2026-12-07", "2026-12-07")), 2)
        with self.assertRaises(ValueError):
            store.list_entries(self.con, None, "2026-12-08", "2026-12-01")
        with self.assertRaises(LookupError):
            store.list_entries(self.con, "Nope")

    def test_delete(self):
        first = store.list_entries(self.con, "Water")[0]["id"]
        store.delete_entry(self.con, first)
        self.assertEqual(store.day(self.con, "2026-12-07")[0]["value"], None)
        with self.assertRaises(LookupError):
            store.delete_entry(self.con, first)

    def test_the_csv_reads_back(self):
        rows = list(csv.reader(io.StringIO(store.export_csv(self.con))))
        self.assertEqual(rows[0], ["metric", "kind", "date", "value"])
        self.assertIn(["Deep sleep", "number", "2026-12-07", "7.5"], rows)
        self.assertIn(["Water", "count", "2026-12-06", "1"], rows)
