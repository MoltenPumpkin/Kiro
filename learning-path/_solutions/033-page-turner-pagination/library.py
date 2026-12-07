"""
library.py: the town library's catalog.

Every function takes an open sqlite3 connection, `con`, first.
"""

SORTS = {
    "title": "title",
    "year": "year DESC, title",
    "author": "author, title",
}


def create_tables(con):
    con.execute(
        "CREATE TABLE IF NOT EXISTS books ("
        " id INTEGER PRIMARY KEY,"
        " title TEXT NOT NULL,"
        " author TEXT NOT NULL,"
        " year INTEGER NOT NULL)"
    )


def add_book(con, title, author, year):
    """Add a book and return its id."""
    cur = con.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", (title, author, year))
    con.commit()
    return cur.lastrowid


def all_titles(con):
    """Every title, A-Z."""
    return [row[0] for row in con.execute("SELECT title FROM books ORDER BY title")]


def filters(author=None, year_from=None, year_to=None):
    """Return (where_sql, values) for the given filters."""
    conditions, values = [], []
    if author is not None:
        conditions.append("author = ?")
        values.append(author)
    if year_from is not None:
        conditions.append("year >= ?")
        values.append(year_from)
    if year_to is not None:
        conditions.append("year <= ?")
        values.append(year_to)
    where = "WHERE " + " AND ".join(conditions) if conditions else ""
    return where, values


def search(con, author=None, year_from=None, year_to=None, sort="title", page=1, per_page=5):
    """Return one page of titles matching every given filter."""
    if sort not in SORTS:
        raise ValueError(f"can't sort by {sort!r}")
    if page < 1 or per_page < 1:
        raise ValueError("page and per_page start at 1")
    where, values = filters(author, year_from, year_to)
    sql = f"SELECT title FROM books {where} ORDER BY {SORTS[sort]} LIMIT ? OFFSET ?"
    rows = con.execute(sql, values + [per_page, (page - 1) * per_page]).fetchall()
    return [row[0] for row in rows]


def page_count(con, per_page=5, author=None):
    """How many pages of `per_page` titles the matching books fill."""
    if per_page < 1:
        raise ValueError("per_page starts at 1")
    where, values = filters(author)
    count = con.execute(f"SELECT COUNT(*) FROM books {where}", values).fetchone()[0]
    return (count + per_page - 1) // per_page
