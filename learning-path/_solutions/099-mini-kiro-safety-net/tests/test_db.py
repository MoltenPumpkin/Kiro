"""Tests for db.py's migrations.   python3 -m unittest discover -s tests"""

import sqlite3
import unittest
from unittest import mock

import db

# The schema as it was before migrations (assignment 91): no user_version.
OLD_SCHEMA = """
CREATE TABLE metrics (name TEXT PRIMARY KEY, kind TEXT NOT NULL DEFAULT 'count',
                      color TEXT NOT NULL DEFAULT '#338ced', position INTEGER NOT NULL DEFAULT 0);
CREATE TABLE entries (id INTEGER PRIMARY KEY, metric TEXT NOT NULL REFERENCES metrics (name)
                      ON UPDATE CASCADE ON DELETE CASCADE, date TEXT NOT NULL, value REAL NOT NULL);
"""


def indexes(con):
    return {row[0] for row in con.execute("SELECT name FROM sqlite_master WHERE type = 'index'")}


class Migrations(unittest.TestCase):

    def test_a_new_database_gets_every_migration(self):
        con = db.connect(":memory:")
        self.assertEqual(db.version(con), len(db.MIGRATIONS))
        self.assertIn("entries_by_date", indexes(con))

    def test_connecting_again_changes_nothing(self):
        con = db.connect(":memory:")
        db.migrate(con)
        self.assertEqual(db.version(con), len(db.MIGRATIONS))

    def test_an_old_database_keeps_its_data(self):
        con = sqlite3.connect(":memory:")
        con.executescript(OLD_SCHEMA + "INSERT INTO metrics (name) VALUES ('Water');"
                          "INSERT INTO entries (metric, date, value) VALUES ('Water', '2026-12-07', 2);")
        db.migrate(con)
        self.assertEqual(db.version(con), 2)
        self.assertEqual(con.execute("SELECT value FROM entries").fetchall(), [(2.0,)])

    def test_a_newer_database_is_refused(self):
        con = sqlite3.connect(":memory:")
        con.execute("PRAGMA user_version = 99")
        with self.assertRaises(RuntimeError):
            db.migrate(con)

    def test_a_failing_migration_changes_nothing(self):
        con = db.connect(":memory:")
        broken = db.MIGRATIONS + ["CREATE TABLE notes (text TEXT); CREATE TABLE oops (;"]
        with mock.patch.object(db, "MIGRATIONS", broken), self.assertRaises(sqlite3.Error):
            db.migrate(con)
        self.assertEqual(db.version(con), 2)
        tables = {row[0] for row in con.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
        self.assertNotIn("notes", tables)
