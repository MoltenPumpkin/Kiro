"""
store.py: everything mini-Kiro knows how to do with its data.

Every function takes an open connection first. They raise ValueError for
bad input and LookupError for things that don't exist; server.py turns
those into 400 and 404 answers.
"""

import datetime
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


def day(con, date):
    """Every metric with its value on `date` (None if nothing is logged)."""
    date = clean_date(date)
    return [dict(metric, value=day_value(con, metric, date)) for metric in list_metrics(con)]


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

