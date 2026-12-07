"""
trophies.py: the Trophy Shelf. One spot per day for each kind of trophy.

Every function takes an open sqlite3 connection, `con`, first.
"""


def create_tables(con):
    con.execute(
        "CREATE TABLE IF NOT EXISTS shelf ("
        " id INTEGER PRIMARY KEY,"
        " day TEXT NOT NULL,"
        " kind TEXT NOT NULL,"
        " count INTEGER NOT NULL,"
        " UNIQUE (day, kind))"
    )


def award(con, day, kind):
    """Put one trophy on the shelf (duplicates raise IntegrityError)."""
    con.execute("INSERT INTO shelf (day, kind, count) VALUES (?, ?, 1)", (day, kind))
    con.commit()
    return 1


def count_of(con, day, kind):
    """The count for that day and kind, or None if there's no spot."""
    row = con.execute("SELECT count FROM shelf WHERE day = ? AND kind = ?", (day, kind)).fetchone()
    return row[0] if row else None


def shelf(con):
    """Every spot as [day, kind, count], by day then kind."""
    return [list(row) for row in con.execute("SELECT day, kind, count FROM shelf ORDER BY day, kind")]


def set_count(con, day, kind, count):
    """Make the count exactly `count` (insert or replace)."""
    if count < 0:
        raise ValueError("counts can't be negative")
    con.execute(
        "INSERT INTO shelf (day, kind, count) VALUES (?, ?, ?)"
        " ON CONFLICT (day, kind) DO UPDATE SET count = excluded.count",
        (day, kind, count),
    )
    con.commit()
    return count_of(con, day, kind)


def add_to(con, day, kind, n=1):
    """Add `n` to the count (starting from 0)."""
    if (count_of(con, day, kind) or 0) + n < 0:
        raise ValueError("counts can't go below 0")
    con.execute(
        "INSERT INTO shelf (day, kind, count) VALUES (?, ?, ?)"
        " ON CONFLICT (day, kind) DO UPDATE SET count = count + excluded.count",
        (day, kind, n),
    )
    con.commit()
    return count_of(con, day, kind)
