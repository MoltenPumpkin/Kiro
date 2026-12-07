"""
migrate.py: upgrades Notes databases from the old layout to the new one.

Every function takes an open sqlite3 connection, `con`, first.
"""

# The newest layout of every table, for a brand new database.
NEW_TABLES = {
    "notes": (
        "CREATE TABLE IF NOT EXISTS notes ("
        " id INTEGER PRIMARY KEY,"
        " text TEXT NOT NULL,"
        " pinned INTEGER NOT NULL DEFAULT 0,"
        " created TEXT NOT NULL DEFAULT '')"
    ),
    "tags": (
        "CREATE TABLE IF NOT EXISTS tags ("
        " id INTEGER PRIMARY KEY,"
        " note_id INTEGER NOT NULL,"
        " tag TEXT NOT NULL)"
    ),
}

# Columns added after the first release: (table, column, definition).
NEW_COLUMNS = [
    ("notes", "pinned", "INTEGER NOT NULL DEFAULT 0"),
    ("notes", "created", "TEXT NOT NULL DEFAULT ''"),
]


def create_old_layout(con):
    """The first release's layout, with 2 notes (people still have files
    like this). The checks use it to make an old database."""
    con.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, text TEXT NOT NULL)")
    if con.execute("SELECT COUNT(*) FROM notes").fetchone()[0] == 0:
        con.execute("INSERT INTO notes (text) VALUES ('Buy milk'), ('Call Gran')")
    con.commit()


def tables(con):
    """The names of every table, A-Z."""
    rows = con.execute("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name")
    return [row[0] for row in rows]


def columns(con, table):
    """The column names of `table`, in order ([] if there's no such table)."""
    return []  # TODO


def create_new_layout(con):
    """Create every table in its newest layout (a brand new install). Commit."""
    # TODO


def upgrade(con):
    """Create any missing table, then add any missing column. Commit, and
    return the changes made, like ["create table tags",
    "add column notes.pinned"], or [] if there was nothing to do."""
    return []  # TODO


# These need the new layout.

def add_note(con, text, pinned=False):
    text = text.strip()
    if not text:
        raise ValueError("a note needs some text")
    cur = con.execute("INSERT INTO notes (text, pinned) VALUES (?, ?)", (text, int(pinned)))
    con.commit()
    return cur.lastrowid


def all_notes(con):
    """Every note as [id, text, pinned, created], in id order."""
    rows = con.execute("SELECT id, text, pinned, created FROM notes ORDER BY id")
    return [list(row) for row in rows]


def tag_note(con, note_id, tag):
    cur = con.execute("INSERT INTO tags (note_id, tag) VALUES (?, ?)", (note_id, tag))
    con.commit()
    return cur.lastrowid
