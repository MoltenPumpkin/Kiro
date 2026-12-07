"""
guestbook.py: the café guestbook.

Every function takes an open sqlite3 connection, `con`, first.
"""


def create_tables(con):
    con.execute(
        "CREATE TABLE IF NOT EXISTS entries ("
        " id INTEGER PRIMARY KEY,"
        " name TEXT NOT NULL,"
        " message TEXT NOT NULL)"
    )


def sign(con, name, message):
    """Add an entry and return its id."""
    cur = con.execute("INSERT INTO entries (name, message) VALUES (?, ?)", (name, message))
    con.commit()
    return cur.lastrowid


def list_entries(con):
    """Return every entry as [id, name, message], oldest first."""
    rows = con.execute("SELECT id, name, message FROM entries ORDER BY id").fetchall()
    return [list(row) for row in rows]


def search(con, word):
    """Return the [id, name, message] of entries whose message contains `word`
    (ignoring capitals), oldest first."""
    rows = con.execute(
        "SELECT id, name, message FROM entries WHERE message LIKE ? ORDER BY id",
        (f"%{word}%",),
    ).fetchall()
    return [list(row) for row in rows]


def entry_count(con):
    """Return how many entries there are."""
    return con.execute("SELECT COUNT(*) FROM entries").fetchone()[0]


def delete_entry(con, entry_id):
    """Delete one entry; return True if it existed."""
    cur = con.execute("DELETE FROM entries WHERE id = ?", (entry_id,))
    con.commit()
    return cur.rowcount == 1
