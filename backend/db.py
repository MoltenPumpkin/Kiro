"""
===============================================================================
 backend/db.py  -  the database: where it is, what's in it, how to open it
===============================================================================

 Everything is stored in one SQLite file, my_data.db, next to server.py.
 (Set the KIRO_DB environment variable to use a different file, e.g. a copy
 for testing: KIRO_DB=test.db python3 server.py)

 Tables
 ------
   metrics      one row per logged entry. The name is from the very first
                version of Kiro and is kept so old databases keep working.
                  id           auto-numbered
                  tracker      which metric it belongs to (trackers.name)
                  date         'YYYY-MM-DD'
                  time         'HH:MM' or 'HH:MM:SS', or '' for "no time"
                  value        the number (1 / 0 for yes / no metrics)
                  data         extra JSON; imports keep the full activity here
                  notes        free text
                  source       NEW: where it came from: 'manual', 'strava',
                               'garmin', 'csv', 'file' ...
                  external_id  NEW: the other app's id for it, so syncing or
                               importing the same thing twice updates it
                               instead of adding a copy
                A metric can't have two entries at the same date and time.

   trackers     one row per metric you track
                  name         lowercase, e.g. 'lift'
                  color        '#rrggbb'
                  icon         an icon name from web/js/icons.js
                  kind         NEW: 'boolean' (yes/no), 'count' (things you
                               add up, e.g. glasses of water) or 'number'
                               (a measurement, e.g. weight)
                  unit         NEW: shown after numbers, e.g. 'kg', 'km'
                  settings     NEW: JSON with the display options; see
                               store.DEFAULT_SETTINGS

   connections  NEW: one row per linked account (e.g. 'strava'), with its
                keys and login tokens as JSON. Stays on this computer.
   imports      NEW: a history of every import and sync
   import_rules NEW: remembers which metric each activity type goes into
                (e.g. Strava "Run" -> run, as distance in km), so the next
                import or sync of that source needs no questions

 Older databases are upgraded in place by initialize(): missing tables and
 columns are added, and nothing is deleted. (An unused 'entries' table from
 the first version may exist in old files; it is left alone.)
===============================================================================
"""

import json
import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path


# -----------------------------------------------------------------------------
# Where things are
# -----------------------------------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent          # the Kiro folder
DB_FILE = Path(os.environ.get("KIRO_DB", ROOT / "my_data.db"))

DEFAULT_COLOR = "#4093e4"
DEFAULT_ICON = "check"

# Colors and icons for the metrics from the first version of Kiro, applied
# when an old database is upgraded.
LEGACY_TRACKERS = {
    "lift": {"color": "#ed1c24", "icon": "dumbbell"},
    "swim": {"color": "#4093e4", "icon": "waves"},
    "run":  {"color": "#13e67b", "icon": "pulse"},
}


# -----------------------------------------------------------------------------
# Opening the database
# -----------------------------------------------------------------------------

@contextmanager
def open_db(path=None):
    """
    Open the database for one job:

        with open_db() as con:
            con.execute(...)

    When the block ends normally the changes are saved (committed); if an
    error happens inside it, every change from the block is undone (rolled
    back), so nothing is ever half-saved. The connection is always closed.

    Rows come back as sqlite3.Row, readable by name: row["tracker"].

    No database file is needed to start with: if it doesn't exist (a fresh
    copy of Kiro, or my_data.db was deleted, even while Kiro is running) a
    new, empty one is made here with every table, and its folder too.
    """
    path = Path(path or DB_FILE)
    is_new = not path.exists()
    if is_new:
        path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(path, timeout=10)
    con.row_factory = sqlite3.Row
    try:
        with con:          # sqlite3's own "commit on success, roll back on error"
            if is_new:
                set_up(con)
            yield con
    finally:
        con.close()


# -----------------------------------------------------------------------------
# The tables
# -----------------------------------------------------------------------------

# Every table as it looks in a brand new database. "IF NOT EXISTS" leaves
# existing tables alone; their missing columns are added by NEW_COLUMNS.
TABLES = [
    """
    CREATE TABLE IF NOT EXISTS metrics (
        id           INTEGER PRIMARY KEY,
        tracker      TEXT NOT NULL,
        date         TEXT NOT NULL,              -- 'YYYY-MM-DD'
        time         TEXT NOT NULL DEFAULT '',   -- 'HH:MM[:SS]', or '' for no time
        value        REAL,
        data         TEXT,                       -- extra JSON
        notes        TEXT,
        source       TEXT NOT NULL DEFAULT 'manual',
        external_id  TEXT,
        UNIQUE (tracker, date, time)
    )
    """,
    f"""
    CREATE TABLE IF NOT EXISTS trackers (
        name      TEXT PRIMARY KEY,
        color     TEXT NOT NULL,
        icon      TEXT NOT NULL DEFAULT '{DEFAULT_ICON}',
        kind      TEXT NOT NULL DEFAULT 'count',
        unit      TEXT NOT NULL DEFAULT '',
        settings  TEXT NOT NULL DEFAULT '{{}}'
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS connections (
        name      TEXT PRIMARY KEY,              -- e.g. 'strava'
        settings  TEXT NOT NULL DEFAULT '{}'     -- JSON: keys, tokens, last sync
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS imports (
        id        INTEGER PRIMARY KEY,
        source    TEXT NOT NULL,                 -- 'strava', 'garmin', 'csv' ...
        filename  TEXT NOT NULL DEFAULT '',      -- '' for an account sync
        created   TEXT NOT NULL,                 -- when, 'YYYY-MM-DD HH:MM:SS'
        added     INTEGER NOT NULL DEFAULT 0,
        updated   INTEGER NOT NULL DEFAULT 0,
        skipped   INTEGER NOT NULL DEFAULT 0
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS import_rules (
        source         TEXT NOT NULL,            -- 'strava', 'garmin', 'file'
        activity_type  TEXT NOT NULL,            -- e.g. 'Run'
        tracker        TEXT,                     -- metric name, or NULL = skip
        field          TEXT NOT NULL,            -- e.g. 'distance_km'
        PRIMARY KEY (source, activity_type)
    )
    """,
]

# Columns added after a table was first released: (table, column, definition).
# initialize() adds each one that an older database is missing.
NEW_COLUMNS = [
    ("metrics",  "source",      "TEXT NOT NULL DEFAULT 'manual'"),
    ("metrics",  "external_id", "TEXT"),
    ("trackers", "icon",        f"TEXT NOT NULL DEFAULT '{DEFAULT_ICON}'"),
    ("trackers", "kind",        "TEXT NOT NULL DEFAULT 'count'"),
    ("trackers", "unit",        "TEXT NOT NULL DEFAULT ''"),
    ("trackers", "settings",    "TEXT NOT NULL DEFAULT '{}'"),
]

# Indexes make lookups fast. The second one also guarantees that one
# activity from one source is only ever stored once.
INDEXES = [
    "CREATE INDEX IF NOT EXISTS metrics_by_day ON metrics (tracker, date)",
    """CREATE UNIQUE INDEX IF NOT EXISTS metrics_by_source
       ON metrics (source, external_id) WHERE external_id IS NOT NULL""",
]


def column_names(con, table):
    """The names of a table's columns. (PRAGMA table_info lists them.)"""
    return {row["name"] for row in con.execute(f"PRAGMA table_info({table})")}


def initialize(path=None):
    """
    Create the database if it's missing, or bring an existing one up to
    date. Safe to run every time Kiro starts: existing data is never changed
    except to fill in the new columns of an older database.
    """
    with open_db(path) as con:
        set_up(con)


def set_up(con):
    """
    Create any missing tables, columns and indexes on an open connection.
    Running it again changes nothing, so it's used both for brand new files
    (by open_db) and for upgrading older ones (by initialize).
    """
    for sql in TABLES:
        con.execute(sql)

    # Upgrade older tables one missing column at a time.
    for table, column, definition in NEW_COLUMNS:
        if column not in column_names(con, table):
            con.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")
            # Metrics from the first version get their original icons.
            if (table, column) == ("trackers", "icon"):
                for name, legacy in LEGACY_TRACKERS.items():
                    con.execute("UPDATE trackers SET icon = ? WHERE name = ?",
                                (legacy["icon"], name))

    for sql in INDEXES:
        con.execute(sql)

    # Any metric that has entries but no row in trackers (true for every
    # metric in a database made before trackers existed) gets one now.
    orphans = con.execute("""
        SELECT DISTINCT tracker FROM metrics
        WHERE tracker NOT IN (SELECT name FROM trackers)
    """).fetchall()
    for (name,) in orphans:
        legacy = LEGACY_TRACKERS.get(name, {})
        con.execute(
            "INSERT INTO trackers (name, color, icon) VALUES (?, ?, ?)",
            (name, legacy.get("color", DEFAULT_COLOR), legacy.get("icon", DEFAULT_ICON)),
        )


# -----------------------------------------------------------------------------
# Small JSON helpers, used for the settings/data columns
# -----------------------------------------------------------------------------

def load_json(text, default=None):
    """Read a JSON column, giving `default` for empty or broken values."""
    if not text:
        return {} if default is None else default
    try:
        return json.loads(text)
    except (TypeError, ValueError):
        return {} if default is None else default


def dump_json(value):
    """Write a value for a JSON column (None stays NULL)."""
    return None if value is None else json.dumps(value, separators=(",", ":"))
