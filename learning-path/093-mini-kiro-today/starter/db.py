"""
db.py: mini-Kiro's database. Opening it, and creating its tables.

    con = db.connect("minikiro.db")     # also creates the tables if needed
"""

import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS metrics (
    name TEXT PRIMARY KEY,
    kind TEXT NOT NULL DEFAULT 'count' CHECK (kind IN ('count', 'number', 'boolean')),
    color TEXT NOT NULL DEFAULT '#338ced',
    position INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS entries (
    id INTEGER PRIMARY KEY,
    metric TEXT NOT NULL REFERENCES metrics (name) ON UPDATE CASCADE ON DELETE CASCADE,
    date TEXT NOT NULL,
    value REAL NOT NULL
);
CREATE INDEX IF NOT EXISTS entries_by_metric_and_date ON entries (metric, date);
"""


def set_up(con):
    """Create the tables (and index) that don't exist yet."""
    con.executescript(SCHEMA)


def connect(path):
    """Open the database at `path` with foreign keys on, ready to use."""
    con = sqlite3.connect(path)
    con.execute("PRAGMA foreign_keys = ON")
    set_up(con)
    return con
