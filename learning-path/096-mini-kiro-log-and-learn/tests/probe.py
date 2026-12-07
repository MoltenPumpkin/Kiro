"""
probe.py: opens databases with your db.connect().

  old_database(steps)  makes a database the way mini-Kiro did before
                       migrations (assignment 91: tables, no user_version),
                       with Water (count, 2 on 7 December) and Sleep
                       (number, 7.5), then opens it with db.connect() and
                       runs the steps
  new_database(steps)  the same, starting from an empty file

Steps are [function name, arg, ...] and call store.<function>(con, arg, ...).
Between steps that write, the database is closed and opened again. Each
step gives what it returned, or {"error": "ErrorName"}.
"""

import json
import pathlib
import sqlite3
import tempfile

import harness  # noqa: F401  (puts your project on the import path)
import db
import store

OLD_DATABASE = """
CREATE TABLE metrics (
    name TEXT PRIMARY KEY,
    kind TEXT NOT NULL DEFAULT 'count' CHECK (kind IN ('count', 'number', 'boolean')),
    color TEXT NOT NULL DEFAULT '#338ced',
    position INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE entries (
    id INTEGER PRIMARY KEY,
    metric TEXT NOT NULL REFERENCES metrics (name) ON UPDATE CASCADE ON DELETE CASCADE,
    date TEXT NOT NULL,
    value REAL NOT NULL
);
INSERT INTO metrics (name, kind, position) VALUES ('Water', 'count', 0), ('Sleep', 'number', 1);
INSERT INTO entries (metric, date, value) VALUES ('Water', '2026-12-07', 2), ('Sleep', '2026-12-07', 7.5);
"""


def run_steps(path, steps):
    results = []
    for name, *args in steps:
        con = db.connect(str(path))
        try:
            results.append(json.loads(json.dumps(getattr(store, name)(con, *args))))
        except Exception as error:
            results.append({"error": type(error).__name__})
        finally:
            con.close()
    return results


def old_database(steps):
    with tempfile.TemporaryDirectory() as folder:
        path = pathlib.Path(folder) / "minikiro.db"
        con = sqlite3.connect(path)
        con.executescript(OLD_DATABASE)
        con.close()
        return run_steps(path, steps)


def new_database(steps):
    with tempfile.TemporaryDirectory() as folder:
        return run_steps(pathlib.Path(folder) / "minikiro.db", steps)
