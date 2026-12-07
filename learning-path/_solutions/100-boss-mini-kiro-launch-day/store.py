"""
store.py: everything mini-Kiro knows how to do with its data.

Every function takes an open connection first. They raise ValueError for
bad input and LookupError for things that don't exist; server.py turns
those into 400 and 404 answers.
"""

import csv
import datetime
import io
import re

KINDS = ("count", "number", "boolean")
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9 _-]{0,29}")
COLOR = re.compile(r"#[0-9a-fA-F]{6}")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
FIELDS = ("name", "kind", "color", "position")


# ---- checking input -----------------------------------------------------------

def clean_name(name):
    if not isinstance(name, str) or not NAME.fullmatch(name.strip()):
        raise ValueError("a metric name is 1-30 letters, digits, spaces, - or _")
    return name.strip()


def clean_kind(kind):
    if kind not in KINDS:
        raise ValueError("kind must be count, number or boolean")
    return kind


def clean_color(color):
    if not isinstance(color, str) or not COLOR.fullmatch(color):
        raise ValueError("color must look like #338ced")
    return color.lower()


def clean_date(text):
    message = "date must be a real date like 2026-12-07"
    if not isinstance(text, str) or not DATE.fullmatch(text):
        raise ValueError(message)
    try:
        datetime.date.fromisoformat(text)
    except ValueError:
        raise ValueError(message) from None
    return text


def clean_value(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("value must be a number")
    return value


# ---- metrics ----------------------------------------------------------------------

def get_metric(con, name):
    row = con.execute("SELECT name, kind, color, position FROM metrics WHERE name = ?", (name,)).fetchone()
    if row is None:
        raise LookupError(f"no metric called {name!r}")
    return dict(zip(FIELDS, row))


def list_metrics(con):
    """Every metric, in the order the user chose."""
    rows = con.execute("SELECT name, kind, color, position FROM metrics ORDER BY position, name")
    return [dict(zip(FIELDS, row)) for row in rows]


def create_metric(con, name, kind="count", color="#338ced"):
    """Add a metric at the end of the list and return it."""
    name, kind, color = clean_name(name), clean_kind(kind), clean_color(color)
    if con.execute("SELECT 1 FROM metrics WHERE name = ? COLLATE NOCASE", (name,)).fetchone():
        raise ValueError(f"there's already a metric called {name}")
    position = con.execute("SELECT COALESCE(MAX(position) + 1, 0) FROM metrics").fetchone()[0]
    con.execute("INSERT INTO metrics (name, kind, color, position) VALUES (?, ?, ?, ?)",
                (name, kind, color, position))
    con.commit()
    return get_metric(con, name)


# ---- days -------------------------------------------------------------------------

def day_value(con, metric, date):
    """A metric's value on one day: the sum for a count, the latest entry otherwise."""
    if metric["kind"] == "count":
        row = con.execute("SELECT SUM(value) FROM entries WHERE metric = ? AND date = ?",
                          (metric["name"], date)).fetchone()
    else:
        row = con.execute("SELECT value FROM entries WHERE metric = ? AND date = ? ORDER BY id DESC LIMIT 1",
                          (metric["name"], date)).fetchone()
    return None if row is None else row[0]


DAY_QUERY = """
WITH that_day AS (                      -- one row per metric logged that day
    SELECT metric, SUM(value) AS total, MAX(id) AS latest
    FROM entries
    WHERE date = ?
    GROUP BY metric
)
SELECT m.name, m.kind, m.color, m.position,
       CASE WHEN m.kind = 'count' THEN d.total ELSE e.value END
FROM metrics AS m
LEFT JOIN that_day AS d ON d.metric = m.name     -- LEFT: keep metrics with nothing logged
LEFT JOIN entries AS e ON e.id = d.latest        -- the latest entry, for numbers and yes / no
ORDER BY m.position, m.name
"""


def day(con, date):
    """
    Every metric with its value on `date` (None if nothing is logged), in
    one query: the sum for a count, the latest entry otherwise, as day_value().
    """
    date = clean_date(date)
    return [dict(zip(FIELDS, row[:4]), value=row[4]) for row in con.execute(DAY_QUERY, (date,))]


def log(con, name, date, mode, value):
    """
    Log a value. mode "add" adds an entry (counts only); "set" replaces the
    day's entries with one (or clears the day when value is None).
    Returns {"metric", "date", "value", "before"}: the day's value afterwards,
    and before (so the page can offer Undo).
    """
    metric = get_metric(con, name)
    date = clean_date(date)
    before = day_value(con, metric, date)
    if mode == "add":
        if metric["kind"] != "count":
            raise ValueError("only counts can be added to; use mode set")
        con.execute("INSERT INTO entries (metric, date, value) VALUES (?, ?, ?)",
                    (name, date, clean_value(value)))
    elif mode == "set":
        if value is not None:
            value = clean_value(value)
            if metric["kind"] == "boolean" and value not in (0, 1):
                raise ValueError("a yes/no metric takes 1 or 0")
        con.execute("DELETE FROM entries WHERE metric = ? AND date = ?", (name, date))
        if value is not None:
            con.execute("INSERT INTO entries (metric, date, value) VALUES (?, ?, ?)", (name, date, value))
    else:
        raise ValueError("mode must be add or set")
    con.commit()
    return {"metric": name, "date": date, "value": day_value(con, metric, date), "before": before}


def update_metric(con, name, changes):
    """Rename a metric and/or change its color. Its entries follow a new name."""
    metric = get_metric(con, name)
    unknown = set(changes) - {"name", "color"}
    if unknown:
        raise ValueError("only name and color can change")
    if "color" in changes:
        con.execute("UPDATE metrics SET color = ? WHERE name = ?", (clean_color(changes["color"]), name))
    if "name" in changes:
        new = clean_name(changes["name"])
        taken = con.execute("SELECT 1 FROM metrics WHERE name = ? COLLATE NOCASE AND name != ?",
                            (new, name)).fetchone()
        if taken:
            raise ValueError(f"there's already a metric called {new}")
        con.execute("UPDATE metrics SET name = ? WHERE name = ?", (new, name))
        metric["name"] = new
    con.commit()
    return get_metric(con, metric["name"])


def reorder(con, names):
    """Put the metrics in this order. `names` must list every metric once."""
    current = {metric["name"] for metric in list_metrics(con)}
    if not isinstance(names, list) or len(names) != len(set(names)) or set(names) != current:
        raise ValueError("names must list every metric exactly once")
    for position, name in enumerate(names):
        con.execute("UPDATE metrics SET position = ? WHERE name = ?", (position, name))
    con.commit()
    return list_metrics(con)


def delete_metric(con, name):
    """Delete a metric and everything logged for it."""
    get_metric(con, name)
    con.execute("DELETE FROM metrics WHERE name = ?", (name,))
    con.commit()
    return {"deleted": name}


# ---- a year of one metric (the Insights page) -----------------------------------

def clean_year(text):
    """A year from 1000 to 9999, from text like "2026"."""
    try:
        year = int(text)
    except (TypeError, ValueError):
        raise ValueError("year must be a whole number") from None
    if not 1000 <= year <= 9999:
        raise ValueError("year must be from 1000 to 9999")
    return year


def year(con, name, year):
    """
    {"metric", "year", "days": {date: value}}: every day of `year` with
    something logged. A count's day is its sum; any other metric's is its
    latest entry, as in day_value().
    """
    metric = get_metric(con, name)
    year = clean_year(year)
    start, end = f"{year:04d}-01-01", f"{year + 1:04d}-01-01"     # end is the day after
    if metric["kind"] == "count":
        rows = con.execute(
            "SELECT date, SUM(value) FROM entries"
            " WHERE metric = ? AND date >= ? AND date < ?"
            " GROUP BY date ORDER BY date",
            (name, start, end),
        ).fetchall()
    else:
        rows = con.execute(
            "SELECT date, value FROM entries AS e"
            " WHERE metric = ? AND date >= ? AND date < ?"
            " AND id = (SELECT MAX(id) FROM entries WHERE metric = e.metric AND date = e.date)"
            " ORDER BY date",
            (name, start, end),
        ).fetchall()
    return {"metric": name, "year": year, "days": {date: value for date, value in rows}}


# ---- every entry, one by one (the Entries page and the CSV export) --------------

ENTRY_FIELDS = ("id", "metric", "date", "value")


def list_entries(con, metric=None, start=None, end=None):
    """
    Entries newest first (by date, then the order they were made), as
    [{"id", "metric", "date", "value"}], optionally only one metric's and
    only from `start` to `end` (both included).
    """
    where, args = [], []
    if metric:
        get_metric(con, metric)                  # LookupError if there's no such metric
        where.append("metric = ?")
        args.append(metric)
    if start:
        where.append("date >= ?")
        args.append(clean_date(start))
    if end:
        where.append("date <= ?")
        args.append(clean_date(end))
    if start and end and clean_date(start) > clean_date(end):
        raise ValueError("from must not be after to")
    sql = "SELECT id, metric, date, value FROM entries"
    if where:
        sql += " WHERE " + " AND ".join(where)
    rows = con.execute(sql + " ORDER BY date DESC, id DESC", args)
    return [dict(zip(ENTRY_FIELDS, row)) for row in rows]


def delete_entry(con, entry_id):
    """Delete one entry by its id. Returns {"deleted": id}."""
    if con.execute("DELETE FROM entries WHERE id = ?", (entry_id,)).rowcount == 0:
        raise LookupError(f"no entry {entry_id}")
    con.commit()
    return {"deleted": entry_id}


def csv_value(value):
    """2.0 -> "2", 7.5 -> "7.5": no needless ".0" in the export."""
    return str(int(value)) if float(value).is_integer() else repr(value)


def export_csv(con):
    """Every entry as CSV text: metric,kind,date,value, in metric order, oldest first."""
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["metric", "kind", "date", "value"])
    rows = con.execute(
        "SELECT m.name, m.kind, e.date, e.value FROM entries AS e JOIN metrics AS m ON m.name = e.metric"
        " ORDER BY m.position, m.name, e.date, e.id")
    for name, kind, date, value in rows:
        writer.writerow([name, kind, date, csv_value(value)])
    return out.getvalue()

