"""
events.py: the Activity Log.

Every function takes an open sqlite3 connection, `con`, first.
Run `python3 events.py` to time a search on 100,000 events.
"""

import datetime
import sqlite3
import time

EVENTS_ON = "SELECT id, value FROM events WHERE kind = ? AND day = ? ORDER BY id"


def create_tables(con):
    con.execute(
        "CREATE TABLE IF NOT EXISTS events ("
        " id INTEGER PRIMARY KEY,"
        " source TEXT NOT NULL DEFAULT 'manual',"
        " external_id TEXT,"
        " kind TEXT NOT NULL,"
        " day TEXT NOT NULL,"
        " value REAL)"
    )


def add_event(con, kind, day, value, source="manual", external_id=None):
    cur = con.execute(
        "INSERT INTO events (source, external_id, kind, day, value) VALUES (?, ?, ?, ?, ?)",
        (source, external_id, kind, day, value),
    )
    con.commit()
    return cur.lastrowid


def fill(con, n):
    """Add n made-up events (the same ones every time)."""
    kinds = ["run", "swim", "ride", "walk"]
    start = datetime.date(2020, 1, 1)
    rows = []
    for i in range(n):
        day = start + datetime.timedelta(days=i % 1500)
        rows.append((kinds[i % 4], day.isoformat(), i % 50))
    con.executemany("INSERT INTO events (kind, day, value) VALUES (?, ?, ?)", rows)
    con.commit()
    return n


def events_on(con, kind, day):
    """[[id, value], ...] for one kind on one day."""
    return [list(row) for row in con.execute(EVENTS_ON, (kind, day))]


def count_kind(con, kind):
    return con.execute("SELECT COUNT(*) FROM events WHERE kind = ?", (kind,)).fetchone()[0]


def plan(con, sql, params=()):
    """How SQLite would run `sql`: one line of text per step."""
    return [row[3] for row in con.execute("EXPLAIN QUERY PLAN " + sql, params)]


def uses_index(con, sql, params=()):
    """True if the plan for `sql` uses an index."""
    for line in plan(con, sql, params):
        if "USING INDEX" in line or "USING COVERING INDEX" in line:
            return True
    return False


def add_indexes(con):
    """events_by_kind_day on (kind, day), and the partial unique index
    events_by_source on (source, external_id) where external_id isn't NULL.
    Safe to run twice."""
    con.execute("CREATE INDEX IF NOT EXISTS events_by_kind_day ON events (kind, day)")
    con.execute(
        "CREATE UNIQUE INDEX IF NOT EXISTS events_by_source"
        " ON events (source, external_id) WHERE external_id IS NOT NULL"
    )
    con.commit()


def import_event(con, source, external_id, kind, day, value):
    """Add an imported event and return True, or return False if this
    source's event with that id is already stored."""
    try:
        with con:
            con.execute(
                "INSERT INTO events (source, external_id, kind, day, value) VALUES (?, ?, ?, ?, ?)",
                (source, external_id, kind, day, value),
            )
    except sqlite3.IntegrityError:
        return False
    return True


def main():
    con = sqlite3.connect(":memory:")
    create_tables(con)
    fill(con, 100_000)
    for label in ("without an index", "with an index"):
        if label == "with an index":
            add_indexes(con)
        print(label + ":", plan(con, EVENTS_ON, ("run", "2021-06-01")))
        started = time.perf_counter()
        for _ in range(200):
            events_on(con, "run", "2021-06-01")
        print(f"  200 searches took {time.perf_counter() - started:.3f} seconds")


if __name__ == "__main__":
    main()
