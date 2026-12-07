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
        " day TEXT NOT NULL,"
        " minutes INTEGER NOT NULL)"
    )


def add_visit(con, member, day, minutes):
    con.execute("INSERT INTO visits (member, day, minutes) VALUES (?, ?, ?)", (member, day, minutes))
    con.commit()


def rows(con, sql, values=()):
    return [list(row) for row in con.execute(sql, values)]


def visits_per_member(con):
    return rows(con, "SELECT member, COUNT(*) AS visits FROM visits GROUP BY member ORDER BY visits DESC, member")


def minutes_per_member(con):
    return rows(con, "SELECT member, SUM(minutes) AS total FROM visits GROUP BY member ORDER BY total DESC, member")


def first_and_last(con, member):
    return list(con.execute("SELECT MIN(day), MAX(day) FROM visits WHERE member = ?", (member,)).fetchone())


def busiest_day(con):
    row = con.execute(
        "SELECT day, COUNT(*) AS n FROM visits GROUP BY day ORDER BY n DESC, day LIMIT 1"
    ).fetchone()
    return list(row) if row else None


def regulars(con, at_least):
    return [r[0] for r in con.execute(
        "SELECT member FROM visits GROUP BY member HAVING COUNT(*) >= ? ORDER BY member", (at_least,)
    )]


def monthly(con):
    return rows(con,
        "SELECT substr(day, 1, 7) AS month, COUNT(*), ROUND(AVG(minutes), 1)"
        " FROM visits GROUP BY month ORDER BY month")
