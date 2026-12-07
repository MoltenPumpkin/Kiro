"""
===============================================================================
 backend/store.py  -  everything you can do with metrics and entries
===============================================================================

 The rest of the backend never writes SQL for metrics or entries itself; it
 calls the functions here. They are grouped as:

   Metrics      list_trackers, get_tracker, create_tracker, update_tracker,
                delete_tracker, reorder_trackers
   Entries      list_entries, add_entry, update_entry, delete_entry
   Logging      log            - the one-tap logging on the Today page
   Daily values aggregate, overview  - per-day totals, streaks and stats
   Imports      get_rules, save_rules, record_import, list_imports
   Export       export_json, export_csv

 Metric kinds (trackers.kind)
 ----------------------------
   boolean   yes / no. "Yes" is an entry with value 1; "no" is simply no
             entry, which is every day by default. (Old databases may hold
             entries with value 0; they count as "no" too.)
   count     things you add up: workouts, glasses of water, pages. Each tap
             adds `step` (default 1); a day's value is the sum.
   number    a measurement: weight, sleep hours, mood 1-10. A day's value
             is the average of its entries (or min / max / last / sum).

 Metric settings (trackers.settings, JSON)
 -----------------------------------------
   See DEFAULT_SETTINGS below. Missing keys fall back to those defaults, so
   new settings can be added later without touching old metrics.

 Errors: functions raise LookupError when something doesn't exist, and
 sqlite3.IntegrityError when a save would clash with existing data (a name
 that's taken, two entries at the same time). api.py turns those into
 "404 Not found" and "409 Conflict" answers.
===============================================================================
"""

import csv
import io
from datetime import date, datetime, timedelta

from .db import open_db, load_json, dump_json, DEFAULT_COLOR, DEFAULT_ICON


# -----------------------------------------------------------------------------
# Kinds and settings
# -----------------------------------------------------------------------------

KINDS = ("boolean", "count", "number")

# How a day's entries become one value:
#   sum   add them up            avg   their average
#   max   the largest            min   the smallest
#   last  the latest one         count how many entries there are
AGGREGATES = ("sum", "avg", "max", "min", "last", "count")

# The usual aggregate for each kind (yes/no metrics always use max).
DEFAULT_AGGREGATE = {"boolean": "max", "count": "sum", "number": "avg"}

DEFAULT_SETTINGS = {
    "aggregate": None,      # one of AGGREGATES; None = the kind's default
    "goal": None,           # daily target, e.g. 8 (glasses); None = no goal
    "step": 1,              # how much one tap adds, for count metrics
    "show_values": False,   # write each day's number inside its calendar cell
    "color_by": "value",    # 'value': stronger color for bigger days
                            # 'presence': every logged day the same full color
    "position": None,       # order on the page (0 first); None = by name
}


def full_settings(kind, stored):
    """
    A metric's settings with every key filled in: the stored values on top of
    DEFAULT_SETTINGS, and an aggregate that suits the kind.
    """
    settings = {**DEFAULT_SETTINGS, **(stored or {})}
    if kind == "boolean" or settings["aggregate"] not in AGGREGATES:
        settings["aggregate"] = DEFAULT_AGGREGATE.get(kind, "sum")
    return settings


# -----------------------------------------------------------------------------
# Metrics (the trackers table)
# -----------------------------------------------------------------------------

def tracker_from_row(row):
    """Turn a trackers row (plus its entry counts) into a dictionary."""
    tracker = {
        "name": row["name"],
        "color": row["color"],
        "icon": row["icon"],
        "kind": row["kind"] if row["kind"] in KINDS else "count",
        "unit": row["unit"],
    }
    tracker["settings"] = full_settings(tracker["kind"], load_json(row["settings"]))
    for key in ("entries", "first_date", "last_date"):
        if key in row.keys():
            tracker[key] = row[key]
    return tracker


def sort_trackers(trackers):
    """
    Order metrics by their saved position. Ones without a position (metrics
    from older versions, before they could be reordered) go first, A-Z, so
    they stay ahead of metrics added since.
    """
    def key(tracker):
        position = tracker["settings"]["position"]
        return (position if position is not None else -1, tracker["name"])
    return sorted(trackers, key=key)


def list_trackers():
    """
    Every metric, in page order, each with:
        name, color, icon, kind, unit, settings,
        entries (how many), first_date and last_date (or None)
    """
    with open_db() as con:
        rows = con.execute("""
            SELECT t.*, COUNT(m.id) AS entries,
                   MIN(m.date) AS first_date, MAX(m.date) AS last_date
            FROM trackers t
            LEFT JOIN metrics m ON m.tracker = t.name
            GROUP BY t.name
        """).fetchall()
    return sort_trackers([tracker_from_row(row) for row in rows])


def get_tracker(con, name):
    """One metric, using an open connection. Raises LookupError if missing."""
    row = con.execute("SELECT * FROM trackers WHERE name = ?", (name,)).fetchone()
    if row is None:
        raise LookupError(f"no metric named {name!r}")
    return tracker_from_row(row)


def create_tracker(name, color=DEFAULT_COLOR, icon=DEFAULT_ICON, kind="count",
                   unit="", settings=None, con=None):
    """
    Create a metric; it goes at the end of the page. Raises
    sqlite3.IntegrityError if the name is taken. Pass `con` to make it part
    of a bigger save (imports do this).
    """
    def create(con):
        # New metrics go after every existing one.
        count = con.execute("SELECT COUNT(*) FROM trackers").fetchone()[0]
        stored = {**(settings or {}), "position": count}
        con.execute(
            "INSERT INTO trackers (name, color, icon, kind, unit, settings) VALUES (?, ?, ?, ?, ?, ?)",
            (name, color, icon, kind, unit, dump_json(stored)),
        )

    if con is not None:
        return create(con)
    with open_db() as con:
        create(con)


def update_tracker(name, changes):
    """
    Change a metric. `changes` may hold any of: name (a rename), color, icon,
    kind, unit, settings (only the keys given are changed). A rename moves
    all of the metric's entries and import rules to the new name.
    """
    with open_db() as con:
        tracker = get_tracker(con, name)
        stored = load_json(con.execute(
            "SELECT settings FROM trackers WHERE name = ?", (name,)).fetchone()[0])

        # Settings are merged into what's stored, not replaced.
        if "settings" in changes:
            stored.update(changes["settings"])
        # A new kind gets that kind's usual aggregate unless one was chosen.
        if changes.get("kind", tracker["kind"]) != tracker["kind"] \
                and "aggregate" not in changes.get("settings", {}):
            stored["aggregate"] = None

        con.execute(
            "UPDATE trackers SET color = ?, icon = ?, kind = ?, unit = ?, settings = ? WHERE name = ?",
            (changes.get("color", tracker["color"]), changes.get("icon", tracker["icon"]),
             changes.get("kind", tracker["kind"]), changes.get("unit", tracker["unit"]),
             dump_json(stored), name),
        )

        new_name = changes.get("name")
        if new_name and new_name != name:
            # Raises IntegrityError if the new name is taken, undoing it all.
            con.execute("UPDATE trackers SET name = ? WHERE name = ?", (new_name, name))
            con.execute("UPDATE metrics SET tracker = ? WHERE tracker = ?", (new_name, name))
            con.execute("UPDATE import_rules SET tracker = ? WHERE tracker = ?", (new_name, name))


def delete_tracker(name):
    """
    Delete a metric AND all of its entries. Import rules that pointed at it
    are switched to "skip". Raises LookupError if there's no such metric.
    """
    with open_db() as con:
        get_tracker(con, name)          # raises LookupError if missing
        con.execute("DELETE FROM metrics WHERE tracker = ?", (name,))
        con.execute("UPDATE import_rules SET tracker = NULL WHERE tracker = ?", (name,))
        con.execute("DELETE FROM trackers WHERE name = ?", (name,))


def reorder_trackers(names):
    """Save the page order: `names` lists the metrics, first to last."""
    with open_db() as con:
        for position, name in enumerate(names):
            row = con.execute("SELECT settings FROM trackers WHERE name = ?", (name,)).fetchone()
            if row is None:
                continue
            stored = load_json(row[0])
            stored["position"] = position
            con.execute("UPDATE trackers SET settings = ? WHERE name = ?", (dump_json(stored), name))


# -----------------------------------------------------------------------------
# Entries (the metrics table)
# -----------------------------------------------------------------------------

def entry_from_row(row):
    """Turn a metrics row into a dictionary, with its JSON data unpacked."""
    entry = dict(row)
    entry["data"] = load_json(entry.get("data"), default=None)
    return entry


def list_entries(tracker=None, start=None, end=None, source=None,
                 limit=200, offset=0, newest_first=True):
    """
    Entries matching the filters (each one optional):
        tracker      only this metric
        start, end   only dates from start to end, inclusive ('YYYY-MM-DD')
        source       only from this source ('manual', 'strava', ...)
    Returns {"entries": [...], "total": how many match in all}, so a page
    can show `limit` at a time and offer "load more".
    """
    # The filters become a WHERE clause. Values go in as "?" placeholders,
    # never pasted into the SQL, so nothing typed can change the query.
    conditions, params = [], []
    for column, operator, value in (("tracker", "=", tracker), ("date", ">=", start),
                                    ("date", "<=", end), ("source", "=", source)):
        if value is not None:
            conditions.append(f"{column} {operator} ?")
            params.append(value)
    where = ("WHERE " + " AND ".join(conditions)) if conditions else ""
    order = "DESC" if newest_first else "ASC"

    with open_db() as con:
        total = con.execute(f"SELECT COUNT(*) FROM metrics {where}", params).fetchone()[0]
        rows = con.execute(
            f"SELECT * FROM metrics {where} ORDER BY date {order}, time {order}, id {order} "
            f"LIMIT ? OFFSET ?", params + [limit, offset],
        ).fetchall()
    return {"entries": [entry_from_row(row) for row in rows], "total": total}


def add_entry(tracker, date, value=None, time="", notes=None, source="manual",
              external_id=None, data=None):
    """
    Add an entry and return its id. Raises LookupError if the metric doesn't
    exist, and sqlite3.IntegrityError if it already has an entry at that
    date and time.
    """
    with open_db() as con:
        get_tracker(con, tracker)
        cursor = con.execute(
            """INSERT INTO metrics (tracker, date, time, value, notes, source, external_id, data)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (tracker, date, time or "", value, notes, source, external_id, dump_json(data)),
        )
        return cursor.lastrowid


def update_entry(entry_id, changes):
    """
    Change an entry. `changes` may hold any of: date, time, value, notes.
    Raises LookupError if there's no such entry, and sqlite3.IntegrityError
    if the new date/time clashes with another entry of the same metric.
    """
    allowed = [key for key in ("date", "time", "value", "notes") if key in changes]
    if not allowed:
        return
    assignments = ", ".join(f"{key} = ?" for key in allowed)
    values = [changes[key] if key != "time" else (changes[key] or "") for key in allowed]
    with open_db() as con:
        cursor = con.execute(f"UPDATE metrics SET {assignments} WHERE id = ?", values + [entry_id])
    if cursor.rowcount == 0:
        raise LookupError(f"no entry with id {entry_id}")


def delete_entry(entry_id):
    """
    Delete an entry and return what it was, so the page can offer Undo.
    Raises LookupError if there's no such entry.
    """
    with open_db() as con:
        row = con.execute("SELECT * FROM metrics WHERE id = ?", (entry_id,)).fetchone()
        if row is None:
            raise LookupError(f"no entry with id {entry_id}")
        con.execute("DELETE FROM metrics WHERE id = ?", (entry_id,))
    return entry_from_row(row)


# -----------------------------------------------------------------------------
# One-tap logging (the Today page)
# -----------------------------------------------------------------------------

def log(tracker, day, mode, value, time=""):
    """
    The quick ways of logging, used by the Today page:

      mode "add"  add `value` to the entry at this date and time, creating it
                  if needed. Count metrics send +step, and the minus button
                  or Undo sends -step; an entry that drops to 0 or below is
                  deleted.
      mode "set"  set the day's untimed entry to `value` (number metrics send
                  the number). None deletes it. For a yes/no metric any
                  true value sets "yes" (1), and None, 0 or less removes all
                  the day's entries, which makes the day "no" again.

    Returns the day's new {"value", "entries"} for the page to show.
    """
    with open_db() as con:
        meta = get_tracker(con, tracker)

        if mode == "add":
            con.execute(
                """INSERT INTO metrics (tracker, date, time, value) VALUES (?, ?, ?, ?)
                   ON CONFLICT (tracker, date, time) DO UPDATE SET
                       value = COALESCE(value, 0) + excluded.value""",
                (tracker, day, time, value),
            )
            if value < 0:
                con.execute(
                    "DELETE FROM metrics WHERE tracker = ? AND date = ? AND time = ? AND value <= 0",
                    (tracker, day, time),
                )

        elif mode == "set" and meta["kind"] == "boolean":
            con.execute("DELETE FROM metrics WHERE tracker = ? AND date = ?", (tracker, day))
            if value is not None and value > 0:
                con.execute("INSERT INTO metrics (tracker, date, time, value) VALUES (?, ?, '', 1)",
                            (tracker, day))

        elif mode == "set":
            if value is None:
                con.execute("DELETE FROM metrics WHERE tracker = ? AND date = ? AND time = ''",
                            (tracker, day))
            else:
                con.execute(
                    """INSERT INTO metrics (tracker, date, time, value) VALUES (?, ?, '', ?)
                       ON CONFLICT (tracker, date, time) DO UPDATE SET value = excluded.value""",
                    (tracker, day, value),
                )
        else:
            raise ValueError("mode must be 'add' or 'set'")

        values = [row[0] for row in con.execute(
            "SELECT value FROM metrics WHERE tracker = ? AND date = ? ORDER BY time, id",
            (tracker, day))]
    return {"value": aggregate(values, meta["settings"]["aggregate"]), "entries": len(values)}


# -----------------------------------------------------------------------------
# Daily values, streaks and stats
# -----------------------------------------------------------------------------

def aggregate(values, how):
    """
    Combine one day's entry values (oldest first) into the day's value.
    Empty values are ignored, except by "count". Returns None for no values.
    """
    if how == "count":
        return len(values)
    numbers = [value for value in values if value is not None]
    if not numbers:
        return None
    if how == "avg":
        return sum(numbers) / len(numbers)
    if how == "max":
        return max(numbers)
    if how == "min":
        return min(numbers)
    if how == "last":
        return numbers[-1]
    return sum(numbers)


def is_done(kind, value):
    """
    Whether a day's value counts as "done" for streaks and day counts:
    yes for a yes/no metric, non-zero for a count, anything for a number.
    """
    if value is None:
        return False
    if kind in ("boolean", "count"):
        return value != 0
    return True


def streaks(done_dates, today):
    """
    The current and longest runs of consecutive done days. The current run
    still counts if today isn't logged yet but yesterday was.
    """
    done = set(done_dates)

    current, day = 0, today
    if day.isoformat() not in done:
        day -= timedelta(days=1)
    while day.isoformat() in done:
        current += 1
        day -= timedelta(days=1)

    longest, run, previous = 0, 0, None
    for text in sorted(done):
        this = date.fromisoformat(text)
        run = run + 1 if previous and this - previous == timedelta(days=1) else 1
        longest = max(longest, run)
        previous = this
    return current, longest


def overview(start, end, today):
    """
    Everything the Today and Insights pages draw, in one go. For every
    metric (in page order) returns the metric's details plus:

      days    {date: value} for each date from start to end that has a value
      stats   for start..end:
                done_days   days that count as done
                total       sum of the daily values
                average     average daily value, over days with a value
                best        largest daily value      lowest  smallest
                goal_days   days that met the goal (if there is one)
              and over all time:
                current_streak, longest_streak
                latest      the most recent {date, value} up to `end`

    start, end and today are 'YYYY-MM-DD' strings. `today` comes from the
    browser, so "today" follows the clock of whoever is looking.
    """
    trackers = list_trackers()
    with open_db() as con:
        rows = con.execute(
            "SELECT tracker, date, value FROM metrics ORDER BY tracker, date, time, id"
        ).fetchall()

    # Group every value by metric, then by date: {name: {date: [values]}}
    grouped = {}
    for tracker, day, value in rows:
        grouped.setdefault(tracker, {}).setdefault(day, []).append(value)

    today_date = date.fromisoformat(today)
    for tracker in trackers:
        how = tracker["settings"]["aggregate"]
        kind = tracker["kind"]
        goal = tracker["settings"]["goal"]

        daily = {day: aggregate(values, how) for day, values in grouped.get(tracker["name"], {}).items()}
        done_dates = [day for day, value in daily.items() if is_done(kind, value)]
        current, longest = streaks(done_dates, today_date)

        in_range = {day: value for day, value in daily.items()
                    if start <= day <= end and value is not None}
        values = list(in_range.values())
        latest_day = max((day for day in daily if day <= end and daily[day] is not None), default=None)

        tracker["days"] = in_range
        tracker["stats"] = {
            "done_days": sum(1 for value in values if is_done(kind, value)),
            "total": sum(values) if values else 0,
            "average": sum(values) / len(values) if values else None,
            "best": max(values) if values else None,
            "lowest": min(values) if values else None,
            "goal_days": sum(1 for value in values if goal is not None and value >= goal),
            "current_streak": current,
            "longest_streak": longest,
            "latest": {"date": latest_day, "value": daily[latest_day]} if latest_day else None,
        }
    return trackers


# -----------------------------------------------------------------------------
# Import rules and history
# -----------------------------------------------------------------------------

def get_rules(con, source):
    """The saved mapping for a source: {activity type: {tracker, field}}."""
    rows = con.execute(
        "SELECT activity_type, tracker, field FROM import_rules WHERE source = ?", (source,))
    return {row["activity_type"]: {"tracker": row["tracker"], "field": row["field"]} for row in rows}


def save_rules(con, source, mapping):
    """Remember a mapping (see get_rules) for the next import from `source`."""
    for activity_type, rule in mapping.items():
        con.execute(
            """INSERT INTO import_rules (source, activity_type, tracker, field) VALUES (?, ?, ?, ?)
               ON CONFLICT (source, activity_type) DO UPDATE SET
                   tracker = excluded.tracker, field = excluded.field""",
            (source, activity_type, rule.get("tracker"), rule.get("field") or "count"),
        )


def record_import(con, source, filename, counts):
    """Add a line to the import history."""
    con.execute(
        "INSERT INTO imports (source, filename, created, added, updated, skipped) VALUES (?, ?, ?, ?, ?, ?)",
        (source, filename or "", datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
         counts.get("added", 0), counts.get("updated", 0), counts.get("skipped", 0)),
    )


def list_imports(limit=30):
    """The most recent imports and syncs, newest first."""
    with open_db() as con:
        rows = con.execute("SELECT * FROM imports ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
    return [dict(row) for row in rows]


# -----------------------------------------------------------------------------
# Export (backups)
# -----------------------------------------------------------------------------

def export_json():
    """
    Everything, as one dictionary: a full backup that importers.py can read
    back in ("Kiro backup").
    """
    with open_db() as con:
        trackers = [dict(row) for row in con.execute("SELECT * FROM trackers ORDER BY name")]
        entries = [dict(row) for row in con.execute("SELECT * FROM metrics ORDER BY date, time, id")]
    for tracker in trackers:
        tracker["settings"] = load_json(tracker["settings"])
    for entry in entries:
        entry["data"] = load_json(entry["data"], default=None)
    return {
        "app": "kiro",
        "version": 1,
        "exported": datetime.now().isoformat(timespec="seconds"),
        "trackers": trackers,
        "entries": entries,
    }


EXPORT_COLUMNS = ["tracker", "date", "time", "value", "notes", "source", "external_id", "id"]


def export_csv():
    """All entries as CSV text, one row each, for spreadsheets."""
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(EXPORT_COLUMNS)
    with open_db() as con:
        for row in con.execute(f"SELECT {', '.join(EXPORT_COLUMNS)} FROM metrics ORDER BY date, time, id"):
            writer.writerow(["" if value is None else value for value in row])
    return out.getvalue()
