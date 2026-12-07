"""
db.py: mini-Kiro's database. Opening it, and bringing it up to date.

    con = db.connect("minikiro.db")     # also runs any migrations it still needs

The database remembers which migrations it has had in PRAGMA user_version
(a number SQLite keeps in the file, 0 for a new one). Migration 1 makes
the first tables; each later one changes the schema a step further. To
change the schema, ADD a migration at the end: never edit one that has
already run on someone's database.
"""

import logging
import sqlite3

log = logging.getLogger("minikiro.db")

MIGRATIONS = [
    # 1: the first tables (CREATE ... IF NOT EXISTS, so a database made
    #    before migrations existed passes through it unharmed)
    """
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
    """,
    # 2: the Insights page asks for a range of dates
    """
    CREATE INDEX IF NOT EXISTS entries_by_date ON entries (date);
    """,
]


def version(con):
    """The number of the last migration this database has had."""
    return con.execute("PRAGMA user_version").fetchone()[0]


def migrate(con):
    """Run every migration the database hasn't had yet, each all-or-nothing."""
    current = version(con)
    if current > len(MIGRATIONS):
        raise RuntimeError(f"this database is from a newer mini-Kiro (version {current}); "
                           f"this one knows up to version {len(MIGRATIONS)}")
    for number, sql in enumerate(MIGRATIONS, start=1):
        if number <= current:
            continue
        log.info("migrating the database to version %d", number)
        try:
            con.executescript(f"BEGIN;\n{sql}\nPRAGMA user_version = {number};\nCOMMIT;")
        except sqlite3.Error:
            con.rollback()
            raise


def connect(path):
    """Open the database at `path` with foreign keys on, up to date."""
    con = sqlite3.connect(path)
    con.execute("PRAGMA foreign_keys = ON")
    migrate(con)
    return con
