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
    rules = get_rules(con, source)
    by_type = {}
    for activity in activities:
        by_type.setdefault(activity["type"], []).append(activity)
    types = []
    for kind, group in sorted(by_type.items(), key=lambda item: (-len(item[1]), item[0])):
        dates = [activity["date"] for activity in group]
        types.append({
            "type": kind,
            "count": len(group),
            "first": min(dates),
            "last": max(dates),
            "mapping": rules.get(kind),
            "saved": kind in rules,
        })
    return types


def save(con, source, activities, mapping):
    """Add new activities, update known ones. Returns {"added", "updated", "skipped"}."""
    counts = {"added": 0, "updated": 0, "skipped": 0}
    for activity in activities:
        rule = mapping.get(activity["type"])
        if not rule or not rule.get("metric"):
            counts["skipped"] += 1
            continue
        value = field_value(activity, rule.get("field", "count"))
        if value is None:
            counts["skipped"] += 1
            continue
        external_id = str(activity["external_id"])
        row = con.execute("SELECT id FROM entries WHERE source = ? AND external_id = ?",
                          (source, external_id)).fetchone()
        if row:
            con.execute("UPDATE entries SET metric = ?, date = ?, value = ? WHERE id = ?",
                        (rule["metric"], activity["date"], value, row[0]))
            counts["updated"] += 1
        else:
            con.execute("""INSERT INTO entries (metric, date, value, source, external_id)
                           VALUES (?, ?, ?, ?, ?)""",
                        (rule["metric"], activity["date"], value, source, external_id))
            counts["added"] += 1
    con.commit()
    return counts


def save_rules(con, source, mapping):
    """Remember each type's metric and field for this source."""
    for kind, rule in mapping.items():
        if rule and rule.get("metric"):
            con.execute("INSERT OR REPLACE INTO rules (source, type, metric, field) VALUES (?, ?, ?, ?)",
                        (source, kind, rule["metric"], rule.get("field", "count")))
    con.commit()


def get_rules(con, source):
    """{type: {"metric", "field"}} saved for this source."""
    rows = con.execute("SELECT type, metric, field FROM rules WHERE source = ? ORDER BY type", (source,))
    return {kind: {"metric": metric, "field": field} for kind, metric, field in rows}
