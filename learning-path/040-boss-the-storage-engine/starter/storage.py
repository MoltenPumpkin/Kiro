"""
storage.py: mini-Kiro's storage layer. The only file that talks SQL.

Every function takes an open sqlite3 connection, `con`, first.

Tables
  metrics  name TEXT PRIMARY KEY, kind TEXT NOT NULL DEFAULT 'count',
           aggregate TEXT NOT NULL DEFAULT 'sum'
  entries  id INTEGER PRIMARY KEY, metric TEXT NOT NULL, date TEXT NOT NULL,
           time TEXT NOT NULL DEFAULT '', value REAL,
           UNIQUE (metric, date, time)
  index    entries_by_day ON entries (metric, date)

Old databases have a metrics table WITHOUT the aggregate column.

Errors: an unknown metric raises LookupError; anything else invalid
raises ValueError.
"""

import sqlite3

KINDS = ("count", "number", "boolean")
AGGREGATES = ("sum", "max", "min", "avg", "last")


def set_up(con):
    """Create any missing table and the index, and add metrics.aggregate to
    an old database. Safe to run again."""
    # TODO


def create_metric(con, name, kind="count", aggregate="sum"):
    """Add a metric and return its (stripped) name. An empty name, an
    unknown kind or aggregate, or a name that exists raises ValueError."""
    return None  # TODO


def list_metrics(con):
    """[[name, kind, aggregate], ...], A-Z."""
    return []  # TODO


def add_entry(con, metric, day, value, time=""):
    """Add one entry and return its id. Another entry at the same metric,
    day and time raises ValueError."""
    return None  # TODO


def log(con, metric, day, mode, value, time=""):
    """Quick logging, all in one transaction:

    "add"  add `value` to the entry at this day and time (creating it). If
           it drops to 0 or below, the entry is deleted.
    "set"  make the entry at this day and time exactly `value`; None
           deletes it.

    Another mode raises ValueError, and so does "add" with None.
    Returns day_value(con, metric, day)."""
    return None  # TODO


def day_value(con, metric, day):
    """{"value": the day's values added up with the metric's aggregate,
    "entries": how many entries the day has}. With no entries:
    {"value": None, "entries": 0}.

    sum, max, min: as named; avg: rounded to 2 decimals;
    last: the value with the latest time."""
    return None  # TODO


def entries(con, metric=None, start=None, end=None, page=1, per_page=10):
    """One page of entries as [id, metric, date, time, value], newest first
    (date, then time, then id, all descending). start and end are
    inclusive dates. page or per_page below 1 raises ValueError."""
    return []  # TODO


def delete_entry(con, entry_id):
    """Delete one entry; True if it existed."""
    return False  # TODO
