"""
db.py: mini-Kiro's database. Opening it, and creating its tables.

    con = db.connect("minikiro.db")     # also creates the tables if needed
"""

import sqlite3

SCHEMA = """
-- TODO: the metrics table (name, kind, color, position) and the entries
-- table (id, metric, date, value), as described in the handout.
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
