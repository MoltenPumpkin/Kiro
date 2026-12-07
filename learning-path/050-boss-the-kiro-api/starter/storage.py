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

TABLES = [
    "CREATE TABLE IF NOT EXISTS metrics ("
    " name TEXT PRIMARY KEY,"
    " kind TEXT NOT NULL DEFAULT 'count',"
    " aggregate TEXT NOT NULL DEFAULT 'sum')",
    "CREATE TABLE IF NOT EXISTS entries ("
    " id INTEGER PRIMARY KEY,"
    " metric TEXT NOT NULL,"
    " date TEXT NOT NULL,"
    " time TEXT NOT NULL DEFAULT '',"
    " value REAL,"
    " UNIQUE (metric, date, time))",
]
NEW_COLUMNS = [("metrics", "aggregate", "TEXT NOT NULL DEFAULT 'sum'")]
INDEXES = ["CREATE INDEX IF NOT EXISTS entries_by_day ON entries (metric, date)"]


def columns(con, table):
    return [row[1] for row in con.execute(f"PRAGMA table_info({table})")]


def set_up(con):
    """Create any missing table and the index, and add metrics.aggregate to
    an old database. Safe to run again."""
    with con:
        for sql in TABLES:
            con.execute(sql)
        for table, column, definition in NEW_COLUMNS:
            if column not in columns(con, table):
                con.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")
        for sql in INDEXES:
            con.execute(sql)


def get_metric(con, name):
    """(kind, aggregate) for a metric, or LookupError."""
    row = con.execute("SELECT kind, aggregate FROM metrics WHERE name = ?", (name,)).fetchone()
    if row is None:
        raise LookupError(f"no metric called {name!r}")
    return row


def create_metric(con, name, kind="count", aggregate="sum"):
    """Add a metric and return its (stripped) name."""
    name = name.strip()
    if not name:
        raise ValueError("a metric needs a name")
    if kind not in KINDS:
        raise ValueError(f"kind must be one of {KINDS}")
    if aggregate not in AGGREGATES:
        raise ValueError(f"aggregate must be one of {AGGREGATES}")
    try:
        with con:
            con.execute("INSERT INTO metrics (name, kind, aggregate) VALUES (?, ?, ?)", (name, kind, aggregate))
    except sqlite3.IntegrityError:
        raise ValueError(f"{name!r} already exists") from None
    return name


def list_metrics(con):
    """[[name, kind, aggregate], ...], A-Z."""
    return [list(row) for row in con.execute("SELECT name, kind, aggregate FROM metrics ORDER BY name")]


def add_entry(con, metric, day, value, time=""):
    """Add one entry and return its id."""
    get_metric(con, metric)
    try:
        with con:
            cur = con.execute(
                "INSERT INTO entries (metric, date, time, value) VALUES (?, ?, ?, ?)",
                (metric, day, time, value),
            )
    except sqlite3.IntegrityError:
        raise ValueError(f"{metric} already has an entry at {day} {time}".rstrip()) from None
    return cur.lastrowid


def log(con, metric, day, mode, value, time=""):
    """Quick logging ("add" or "set"), all in one transaction."""
    get_metric(con, metric)
    if mode not in ("add", "set"):
        raise ValueError("mode must be 'add' or 'set'")
    if mode == "add" and value is None:
        raise ValueError("'add' needs a number")
    where = (metric, day, time)
    with con:
        if mode == "add":
            con.execute(
                "INSERT INTO entries (metric, date, time, value) VALUES (?, ?, ?, ?)"
                " ON CONFLICT (metric, date, time) DO UPDATE SET value = COALESCE(value, 0) + excluded.value",
                where + (value,),
            )
            con.execute("DELETE FROM entries WHERE metric = ? AND date = ? AND time = ? AND value <= 0", where)
        elif value is None:
            con.execute("DELETE FROM entries WHERE metric = ? AND date = ? AND time = ?", where)
        else:
            con.execute(
                "INSERT INTO entries (metric, date, time, value) VALUES (?, ?, ?, ?)"
                " ON CONFLICT (metric, date, time) DO UPDATE SET value = excluded.value",
                where + (value,),
            )
    return day_value(con, metric, day)


def day_value(con, metric, day):
    """{"value": ..., "entries": n} for one day, using the metric's aggregate."""
    how = get_metric(con, metric)[1]
    rows = con.execute(
        "SELECT value FROM entries WHERE metric = ? AND date = ? ORDER BY time, id", (metric, day)
    ).fetchall()
    values = [row[0] for row in rows if row[0] is not None]
    if not values:
        return {"value": None, "entries": len(rows)}
    if how == "sum":
        value = sum(values)
    elif how == "max":
        value = max(values)
    elif how == "min":
        value = min(values)
    elif how == "avg":
        value = round(sum(values) / len(values), 2)
    else:
        value = values[-1]
    return {"value": value, "entries": len(rows)}


def entries(con, metric=None, start=None, end=None, page=1, per_page=10):
    """One page of entries as [id, metric, date, time, value], newest first."""
    if page < 1 or per_page < 1:
        raise ValueError("page and per_page start at 1")
    conditions, values = [], []
    if metric is not None:
        conditions.append("metric = ?")
        values.append(metric)
    if start is not None:
        conditions.append("date >= ?")
        values.append(start)
    if end is not None:
        conditions.append("date <= ?")
        values.append(end)
    where = "WHERE " + " AND ".join(conditions) if conditions else ""
    rows = con.execute(
        f"SELECT id, metric, date, time, value FROM entries {where}"
        " ORDER BY date DESC, time DESC, id DESC LIMIT ? OFFSET ?",
        values + [per_page, (page - 1) * per_page],
    )
    return [list(row) for row in rows]


def delete_entry(con, entry_id):
    """Delete one entry; True if it existed."""
    with con:
        cur = con.execute("DELETE FROM entries WHERE id = ?", (entry_id,))
    return cur.rowcount == 1
