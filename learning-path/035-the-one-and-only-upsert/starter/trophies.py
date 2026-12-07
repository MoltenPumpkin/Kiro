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
    """Put one trophy on the shelf. A second award for the same day and kind
    raises sqlite3.IntegrityError. Returns the count (always 1)."""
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
    """Make the count exactly `count` (insert or replace). Below 0 raises
    ValueError. Returns the new count."""
    return None  # TODO


def add_to(con, day, kind, n=1):
    """Add `n` to the count (starting from 0). A result below 0 raises
    ValueError and changes nothing. Returns the new count."""
    return None  # TODO
