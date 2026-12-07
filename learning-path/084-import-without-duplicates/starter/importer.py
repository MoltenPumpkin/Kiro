"""
importer.py: import activities (runs, rides...) into metrics, any number of
times, without duplicates.

An activity is a dict like
    {"external_id": "9001", "type": "Run", "date": "2026-12-01",
     "distance_m": 5200, "duration_s": 1800}
A mapping says where each type goes:
    {"Run": {"metric": "running", "field": "distance_km"}, "Swim": {"metric": None}}
"""

SCHEMA = """
CREATE TABLE IF NOT EXISTS entries (
    id INTEGER PRIMARY KEY,
    metric TEXT NOT NULL,
    date TEXT NOT NULL,
    value REAL NOT NULL,
    source TEXT NOT NULL,
    external_id TEXT NOT NULL,
    UNIQUE (source, external_id)
);
CREATE TABLE IF NOT EXISTS rules (
    source TEXT NOT NULL,
    type TEXT NOT NULL,
    metric TEXT NOT NULL,
    field TEXT NOT NULL,
    PRIMARY KEY (source, type)
);
"""


def set_up(con):
    con.executescript(SCHEMA)


def field_value(activity, field):
    """The number to store: "count" (1), "distance_km", "minutes"; None if missing."""
    if field == "count":
        return 1
    if field == "distance_km" and activity.get("distance_m") is not None:
        return round(activity["distance_m"] / 1000, 2)
    if field == "minutes" and activity.get("duration_s") is not None:
        return round(activity["duration_s"] / 60, 1)
    return None


def preview(con, source, activities):
    """One dict per type: type, count, first, last, mapping, saved."""
    # TODO
    return []


def save(con, source, activities, mapping):
    """Add new activities, update known ones. Returns {"added", "updated", "skipped"}."""
    # TODO
    return {"added": 0, "updated": 0, "skipped": 0}


def save_rules(con, source, mapping):
    """Remember each type's metric and field for this source."""
    # TODO


def get_rules(con, source):
    """{type: {"metric", "field"}} saved for this source."""
    # TODO
    return {}
