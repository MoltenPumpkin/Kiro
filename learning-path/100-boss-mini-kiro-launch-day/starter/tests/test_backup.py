"""Tests for backup.py.   python3 -m unittest discover -s tests"""

import datetime
import pathlib
import sqlite3
import tempfile
import unittest

import backup
import db
import store


def at(hour, day=7):
    return datetime.datetime(2026, 12, day, hour, 0, 0)


class Backups(unittest.TestCase):

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = pathlib.Path(folder.name)
        self.db = self.folder / "minikiro.db"
        self.backups = self.folder / "backups"
        con = db.connect(str(self.db))
        store.create_metric(con, "Water")
        store.log(con, "Water", "2026-12-07", "add", 2)
        con.close()

    def water(self, path=None):
        con = db.connect(str(path or self.db))
        try:
            return store.day(con, "2026-12-07")[0]["value"]
        finally:
            con.close()

    def test_a_backup_holds_the_data(self):
        made = backup.backup(self.db, self.backups, now=at(3))["made"]
        self.assertEqual(made, "minikiro-2026-12-07-030000.db")
        self.assertEqual(self.water(self.backups / made), 2)

    def test_only_the_newest_seven_are_kept(self):
        for day in range(1, 10):
            result = backup.backup(self.db, self.backups, now=at(3, day))
        self.assertEqual(result["removed"], ["minikiro-2026-12-02-030000.db"])
        self.assertEqual(len(backup.list_backups(self.backups)), 7)
        self.assertEqual(backup.list_backups(self.backups)[-1], "minikiro-2026-12-03-030000.db")

    def test_restore_puts_the_old_data_back(self):
        made = backup.backup(self.db, self.backups, now=at(3))["made"]
        con = db.connect(str(self.db))
        store.log(con, "Water", "2026-12-07", "add", 5)
        con.close()
        result = backup.restore(self.backups / made, self.db, now=at(9))
        self.assertEqual(self.water(), 2)
        self.assertEqual(self.water(self.backups / result["saved_first"]), 7)

    def test_a_broken_file_is_refused(self):
        junk = self.folder / "junk.db"
        junk.write_text("not a database")
        with self.assertRaises(ValueError):
            backup.restore(junk, self.db)
        self.assertEqual(self.water(), 2)

    def test_another_database_is_refused(self):
        other = self.folder / "other.db"
        sqlite3.connect(other).execute("CREATE TABLE notes (text TEXT)").connection.commit()
        with self.assertRaises(ValueError):
            backup.restore(other, self.db)

    def test_the_timer_runs_nightly(self):
        units = backup.timer_units("/home/sam/mini kiro")
        self.assertIn("OnCalendar=*-*-* 03:00:00", units["minikiro-backup.timer"])
        self.assertIn('"/home/sam/mini kiro/backup.py" make', units["minikiro-backup.service"])
