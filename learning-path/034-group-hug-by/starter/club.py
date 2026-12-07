"""
club.py: the Climbing Club's visit statistics.

Every function takes an open sqlite3 connection, `con`, first, and answers
with ONE SQL query. Result rows are returned as lists.
"""


def create_tables(con):
    con.execute(
        "CREATE TABLE IF NOT EXISTS visits ("
        " id INTEGER PRIMARY KEY,"
        " member TEXT NOT NULL,"
        " day TEXT NOT NULL,"          # "2026-12-07"
        " minutes INTEGER NOT NULL)"
    )


def add_visit(con, member, day, minutes):
    con.execute("INSERT INTO visits (member, day, minutes) VALUES (?, ?, ?)", (member, day, minutes))
    con.commit()


def visits_per_member(con):
    """[[member, visits], ...], most visits first; ties A-Z."""
    return []  # TODO


def minutes_per_member(con):
    """[[member, total minutes], ...], most minutes first; ties A-Z."""
    return []  # TODO


def first_and_last(con, member):
    """[first day, last day] for one member, or [None, None]."""
    return [None, None]  # TODO


def busiest_day(con):
    """[day, visits] for the day with most visits (the earliest on a tie),
    or None if there are no visits."""
    return None  # TODO


def regulars(con, at_least):
    """Names of members with at least `at_least` visits, A-Z."""
    return []  # TODO


def monthly(con):
    """[[month, visits, average minutes rounded to 1 decimal], ...],
    oldest month first. A month looks like "2026-12"."""
    return []  # TODO
