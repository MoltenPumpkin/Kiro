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
    raise NotImplementedError("TODO: list_metrics")


def create_metric(con, name, kind="count", color="#338ced"):
    """Add a metric at the end of the list and return it."""
    raise NotImplementedError("TODO: create_metric")


# ---- days -------------------------------------------------------------------------

def day_value(con, metric, date):
    """A metric's value on one day: the sum for a count, the latest entry otherwise."""
    raise NotImplementedError("TODO: day_value")


def day(con, date):
    """Every metric with its value on `date` (None if nothing is logged)."""
    raise NotImplementedError("TODO: day")


def log(con, name, date, mode, value):
    """
    Log a value. mode "add" adds an entry (counts only); "set" replaces the
    day's entries with one (or clears the day when value is None).
    Returns {"metric", "date", "value"}: the day's value afterwards.
    """
    raise NotImplementedError("TODO: log")
