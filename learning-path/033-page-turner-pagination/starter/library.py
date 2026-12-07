"""
library.py: the town library's catalog.

Every function takes an open sqlite3 connection, `con`, first.
"""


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


def search(con, author=None, year_from=None, year_to=None, sort="title", page=1, per_page=5):
    """Return one page of titles matching every given filter.

    author      exact author name
    year_from   books from this year on (inclusive)
    year_to     books up to this year (inclusive)
    sort        "title" (A-Z), "year" (newest first, then title A-Z) or
                "author" (A-Z, then title A-Z)
    page        1 for the first page
    per_page    titles per page

    An unknown sort, or page or per_page below 1, raises ValueError.
    """
    return []  # TODO


def page_count(con, per_page=5, author=None):
    """How many pages of `per_page` titles the matching books fill
    (0 for no books)."""
    return 0  # TODO
