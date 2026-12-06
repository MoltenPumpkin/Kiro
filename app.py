"""
===============================================================================
 app.py  -  Kiro data layer
===============================================================================

 Everything that touches the database (my_data.db) lives in this file, along
 with the code that turns the database into the HTML page.

 The database has two tables:

   trackers  - one row per metric you track (lift, swim, weight, ...)
                 name   TEXT  primary key, always lowercase
                 color  TEXT  '#rrggbb', the color used to draw it
                 icon   TEXT  name of its icon, from icons.py (e.g. 'dumbbell')

   metrics   - one row per logged entry
                 id       INTEGER  auto-numbered
                 tracker  TEXT     which tracker this belongs to
                 date     TEXT     'YYYY-MM-DD'
                 time     TEXT     'HH:MM', or '' for "no specific time"
                 value    REAL     the number you logged (can be empty)
                 data     TEXT     extra JSON, for future use
                 notes    TEXT     free text
               The same tracker can't have two entries at the same date+time.

 Who uses this file:
   server.py           imports these functions to answer the web page
   python3 app.py      (the bottom of this file) logs some test data and
                       writes a static snapshot of the page to kiro.html
===============================================================================
"""

import sqlite3
import calendar
from contextlib import contextmanager
from datetime import date
from jinja2 import Environment, FileSystemLoader, select_autoescape

from icons import ICONS, DEFAULT_ICON


# -----------------------------------------------------------------------------
# Settings
# -----------------------------------------------------------------------------

DB_FILE = "my_data.db"          # the SQLite database file
DB_TABLE = "metrics"            # table holding the logged entries
TRACKER_TABLE = "trackers"      # table holding the list of trackers + colors

# Color swatches offered in the "Metrics" menu. Any color can still be picked
# with the color picker; these are just one-click shortcuts.
COLOR_PRESETS = {
    "red":    "#ed1c24",
    "blue":   "#4093e4",
    "green":  "#13e67b",
    "yellow": "#f5c518",
    "purple": "#a259ff",
    "orange": "#ff8a1f",
}

# Colors and icons for the trackers that existed before the trackers table
# did. They are only used when an older database is upgraded (see
# initialize_db).
METRIC_DIC = {
    "lift": {"color_primary": COLOR_PRESETS["red"],   "icon": "dumbbell"},
    "swim": {"color_primary": COLOR_PRESETS["blue"],  "icon": "waves"},
    "run":  {"color_primary": COLOR_PRESETS["green"], "icon": "pulse"},
}

# Color for any tracker that doesn't have one yet.
DEFAULT_COLOR = COLOR_PRESETS["blue"]


# -----------------------------------------------------------------------------
# Database setup
# -----------------------------------------------------------------------------

@contextmanager
def open_db(filename=DB_FILE):
    """
    Open the database for one job. Use it like this:

        with open_db() as con:
            con.execute(...)

    When the "with" block ends normally, the changes are saved (committed).
    If an error happens inside it, every change from the block is undone
    (rolled back), so nothing is left half-saved. Either way the connection
    is closed, so the database is never left locked for the next request.

    Rows come back as sqlite3.Row, so a column can be read by name
    (row["tracker"]) as well as by position (row[1]).
    """
    con = sqlite3.connect(filename)
    con.row_factory = sqlite3.Row
    try:
        with con:         # sqlite3's own "commit on success, roll back on error"
            yield con
    finally:
        con.close()       # always runs, even after an error


def initialize_db():
    """
    Create the tables if they don't exist yet. Safe to call every time the
    program starts: existing tables and data are left alone.
    """
    with open_db() as con:
        # The table of logged entries.
        con.execute(f'''
            CREATE TABLE IF NOT EXISTS {DB_TABLE} (
                id       INTEGER PRIMARY KEY,
                tracker  TEXT NOT NULL,
                date     TEXT NOT NULL,              -- 'YYYY-MM-DD'
                time     TEXT NOT NULL DEFAULT '',   -- 'HH:MM', or '' for "no specific time"
                value    REAL,
                data     TEXT,
                notes    TEXT,
                UNIQUE (tracker, date, time)
            )
        ''')

        # The table of trackers (metrics), their colors and icons.
        con.execute(f'''
            CREATE TABLE IF NOT EXISTS {TRACKER_TABLE} (
                name   TEXT PRIMARY KEY,             -- lowercase, e.g. 'lift'
                color  TEXT NOT NULL,                -- '#rrggbb'
                icon   TEXT NOT NULL DEFAULT '{DEFAULT_ICON}'   -- a name from icons.py
            )
        ''')

        # Upgrade step 1: a trackers table made before icons existed has no
        # icon column. Add it, then give the original trackers their icons.
        # (PRAGMA table_info lists a table's columns; column 1 is the name.)
        columns = [column[1] for column in con.execute(f"PRAGMA table_info({TRACKER_TABLE})")]
        if "icon" not in columns:
            con.execute(f"ALTER TABLE {TRACKER_TABLE} ADD COLUMN icon TEXT NOT NULL DEFAULT '{DEFAULT_ICON}'")
            for name, settings in METRIC_DIC.items():
                con.execute(f"UPDATE {TRACKER_TABLE} SET icon = ? WHERE name = ?", (settings["icon"], name))

        # Upgrade step 2: any tracker that has entries but no row in the
        # trackers table (true for every tracker in a database made before
        # this table existed) gets a row now, using its old METRIC_DIC color
        # and icon if it had them.
        missing = con.execute(f'''
            SELECT DISTINCT tracker FROM {DB_TABLE}
            WHERE tracker NOT IN (SELECT name FROM {TRACKER_TABLE})
        ''').fetchall()
        for (name,) in missing:
            settings = METRIC_DIC.get(name, {})
            con.execute(
                f"INSERT INTO {TRACKER_TABLE} (name, color, icon) VALUES (?, ?, ?)",
                (name, settings.get("color_primary", DEFAULT_COLOR), settings.get("icon", DEFAULT_ICON)),
            )


def ensure_tracker(con, name):
    """
    Make sure a tracker exists before an entry is saved for it, giving it the
    default color and icon if it's new. Uses the caller's open connection so it is
    part of the same save: if saving the entry fails, this is undone too.
    """
    con.execute(
        f"INSERT OR IGNORE INTO {TRACKER_TABLE} (name, color) VALUES (?, ?)",
        (name, DEFAULT_COLOR),
    )


# -----------------------------------------------------------------------------
# Entries: create, read, update, delete
# -----------------------------------------------------------------------------

def log_metric(tracker, date, value=None, data=None, time=None, notes=None):
    """
    Save an entry, replacing any existing entry for the same tracker, date and
    time. Handy for scripts: running the same line twice doesn't make doubles.
    """
    with open_db() as con:
        ensure_tracker(con, tracker)
        con.execute(f'''
            INSERT INTO {DB_TABLE} (tracker, date, time, value, data, notes)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT (tracker, date, time) DO UPDATE SET
                value = excluded.value,
                data  = excluded.data,
                notes = excluded.notes
        ''', (tracker, date, time or "", value, data, notes))


def add_entry(tracker, date, value=None, time=None, notes=None):
    """
    Save a NEW entry and return its id. Unlike log_metric this never replaces
    anything: if the tracker already has an entry at that date and time,
    sqlite3.IntegrityError is raised so the page can say so.
    """
    with open_db() as con:
        ensure_tracker(con, tracker)
        cursor = con.execute(f'''
            INSERT INTO {DB_TABLE} (tracker, date, time, value, notes)
            VALUES (?, ?, ?, ?, ?)
        ''', (tracker, date, time or "", value, notes))
        return cursor.lastrowid


def get_entries(tracker=None, date=None):
    """
    Return entries as a list of dictionaries, oldest first. Pass a tracker
    and/or a date to only get matching entries; pass nothing to get them all.
    """
    # Build the WHERE part from whichever filters were given. The values go
    # in as "?" placeholders, never pasted into the SQL text, so nothing
    # typed on the page can change the query itself.
    conditions, params = [], []
    if tracker is not None:
        conditions.append("tracker = ?")
        params.append(tracker)
    if date is not None:
        conditions.append("date = ?")
        params.append(date)
    where = ("WHERE " + " AND ".join(conditions)) if conditions else ""

    with open_db() as con:
        rows = con.execute(
            f"SELECT * FROM {DB_TABLE} {where} ORDER BY date, time, id", params
        ).fetchall()
    return [dict(row) for row in rows]


def update_entry(entry_id, value=None, time=None, notes=None):
    """
    Change the value, time and notes of one entry. The tracker, date and extra
    JSON data stay as they are. Raises LookupError if there's no such entry,
    and sqlite3.IntegrityError if the new time clashes with another entry.
    """
    with open_db() as con:
        cursor = con.execute(f'''
            UPDATE {DB_TABLE} SET value = ?, time = ?, notes = ?
            WHERE id = ?
        ''', (value, time or "", notes, entry_id))
    if cursor.rowcount == 0:
        raise LookupError(f"no entry with id {entry_id}")


def delete_entry(entry_id):
    """Delete one entry. Raises LookupError if there's no such entry."""
    with open_db() as con:
        cursor = con.execute(f"DELETE FROM {DB_TABLE} WHERE id = ?", (entry_id,))
    if cursor.rowcount == 0:
        raise LookupError(f"no entry with id {entry_id}")


# -----------------------------------------------------------------------------
# Quick logging: the colored boxes at the top of the page
# -----------------------------------------------------------------------------

def day_total(con, tracker, date):
    """
    Return {"total": sum of values, "count": number of entries} for one
    tracker on one date, using the caller's open connection.
    """
    row = con.execute(f'''
        SELECT COALESCE(SUM(value), 0) AS total, COUNT(*) AS count
        FROM {DB_TABLE} WHERE tracker = ? AND date = ?
    ''', (tracker, date)).fetchone()
    return {"total": row["total"], "count": row["count"]}


def get_day_totals(date):
    """
    Return {tracker name: {"total", "count"}} for every tracker that has
    entries on the given date. Used to show "Today: 2" on the top boxes.
    """
    with open_db() as con:
        rows = con.execute(f'''
            SELECT tracker, COALESCE(SUM(value), 0) AS total, COUNT(*) AS count
            FROM {DB_TABLE} WHERE date = ? GROUP BY tracker
        ''', (date,)).fetchall()
    return {row["tracker"]: {"total": row["total"], "count": row["count"]} for row in rows}


def require_tracker(con, name):
    """Raise LookupError if the tracker doesn't exist (e.g. it was deleted)."""
    found = con.execute(f"SELECT 1 FROM {TRACKER_TABLE} WHERE name = ?", (name,)).fetchone()
    if not found:
        raise LookupError(f"no tracker named {name!r}")


def quick_log(tracker, date, time):
    """
    One click on a top box: add 1 to the tracker at this date and minute.
    The first click in a minute creates an entry with value 1; another click
    in the same minute raises that entry to 2, and so on, instead of failing
    because the minute is taken. Returns the day's new {"total", "count"}.
    """
    with open_db() as con:
        require_tracker(con, tracker)
        con.execute(f'''
            INSERT INTO {DB_TABLE} (tracker, date, time, value)
            VALUES (?, ?, ?, 1)
            ON CONFLICT (tracker, date, time) DO UPDATE SET
                value = COALESCE(value, 0) + 1
        ''', (tracker, date, time))
        return day_total(con, tracker, date)


def undo_quick_log(tracker, date, time):
    """
    The "Undo" button after a quick log: take 1 back off the entry at this
    date and minute, and delete the entry if that leaves it at 0. Returns the
    day's new {"total", "count"}.
    """
    with open_db() as con:
        require_tracker(con, tracker)
        con.execute(f'''
            UPDATE {DB_TABLE} SET value = value - 1
            WHERE tracker = ? AND date = ? AND time = ?
        ''', (tracker, date, time))
        con.execute(f'''
            DELETE FROM {DB_TABLE}
            WHERE tracker = ? AND date = ? AND time = ? AND value <= 0
        ''', (tracker, date, time))
        return day_total(con, tracker, date)


# -----------------------------------------------------------------------------
# Trackers (metrics): create, read, update, delete
# -----------------------------------------------------------------------------

def get_trackers():
    """
    Return every tracker as a dictionary:
        {"name", "color", "icon", "rgb", "entries"}
    "rgb" is the color written as "r g b" for the CSS (see hex_to_rgb), and
    "entries" is how many entries the tracker has. Sorted by name.
    """
    with open_db() as con:
        rows = con.execute(f'''
            SELECT t.name, t.color, t.icon, COUNT(m.id) AS entries
            FROM {TRACKER_TABLE} t
            LEFT JOIN {DB_TABLE} m ON m.tracker = t.name
            GROUP BY t.name
            ORDER BY t.name
        ''').fetchall()
    return [dict(row, rgb=hex_to_rgb(row["color"])) for row in rows]


def add_tracker(name, color=DEFAULT_COLOR, icon=DEFAULT_ICON):
    """
    Create a new tracker. Raises sqlite3.IntegrityError if one with that name
    already exists.
    """
    with open_db() as con:
        con.execute(
            f"INSERT INTO {TRACKER_TABLE} (name, color, icon) VALUES (?, ?, ?)",
            (name, color, icon),
        )


def update_tracker(name, color=None, icon=None):
    """
    Change a tracker's color and/or icon; whichever is None stays as it is.
    Raises LookupError if there's no such tracker.
    """
    with open_db() as con:
        # COALESCE(?, color) means "the new value, or the old one if None".
        cursor = con.execute(f'''
            UPDATE {TRACKER_TABLE}
            SET color = COALESCE(?, color), icon = COALESCE(?, icon)
            WHERE name = ?
        ''', (color, icon, name))
    if cursor.rowcount == 0:
        raise LookupError(f"no tracker named {name!r}")


def delete_tracker(name):
    """
    Delete a tracker AND every entry logged for it. This can't be undone, so
    the page asks for confirmation first. Raises LookupError if there's no
    such tracker (and then nothing is deleted).
    """
    with open_db() as con:
        cursor = con.execute(f"DELETE FROM {TRACKER_TABLE} WHERE name = ?", (name,))
        if cursor.rowcount == 0:
            # Raising inside the "with" block undoes the whole job.
            raise LookupError(f"no tracker named {name!r}")
        con.execute(f"DELETE FROM {DB_TABLE} WHERE tracker = ?", (name,))


# -----------------------------------------------------------------------------
# Helpers for printing and formatting
# -----------------------------------------------------------------------------

def print_db(filename=DB_FILE, max_width=60):
    """Print every table in the database as a text table, for debugging."""
    con = sqlite3.connect(filename)
    tables = con.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'"
    ).fetchall()

    for (table,) in tables:
        cursor = con.execute(f"SELECT * FROM {table}")
        headers = [col[0] for col in cursor.description]
        rows = [["" if v is None else str(v) for v in row] for row in cursor.fetchall()]

        # Shorten long values (like JSON) so the table stays readable
        rows = [[v if len(v) <= max_width else v[:max_width - 3] + "..." for v in row] for row in rows]

        # Each column is as wide as its longest value or header
        widths = [max(len(h), *(len(row[i]) for row in rows)) if rows else len(h)
                  for i, h in enumerate(headers)]

        line = "+" + "+".join("-" * (w + 2) for w in widths) + "+"
        print(f"\n{table} ({len(rows)} rows)")
        print(line)
        print("| " + " | ".join(h.ljust(w) for h, w in zip(headers, widths)) + " |")
        print(line)
        for row in rows:
            print("| " + " | ".join(v.ljust(w) for v, w in zip(row, widths)) + " |")
        print(line)

    con.close()


def remove_empty_lines(filename):
    """Rewrite a file without its blank lines (tidies the generated kiro.html)."""
    with open(filename, "r") as file:
        lines = file.readlines()

    with open(filename, "w") as file:
        for line in lines:
            if line.strip() != "":
                file.write(line)


def hex_to_rgb(color):
    """
    Turn '#ed1c24' into '237 28 36'. The page's CSS uses this form so it can
    add see-through versions of the color: rgb(237 28 36 / .35).
    """
    color = color.lstrip("#")
    return " ".join(str(int(color[i:i + 2], 16)) for i in (0, 2, 4))


def empty_year(year, base_value=0.0):
    """
    Every month of the year, with every day set to base_value:
        {"january": {1: 0.0, 2: 0.0, ...}, "february": {...}, ...}
    """
    months = {}
    for month_num in range(1, 13):
        month_name = date(year, month_num, 1).strftime("%B").lower()
        days_in_month = calendar.monthrange(year, month_num)[1]  # handles leap years

        months[month_name] = {}
        for day in range(1, days_in_month + 1):
            months[month_name][day] = base_value
    return months


def format_cells_by_months(filename=DB_FILE, year=2026):
    """
    Total up each tracker's values per day, for one year:
        {"lift": {"january": {1: 0.0, 2: 1.0, ...}, ...}, "swim": {...}}

    Every tracker appears, even one with no entries yet (all zeros), so a
    newly added metric shows up on the page straight away.
    """
    # Start every tracker with a year of zeros...
    data_in_months = {tracker["name"]: empty_year(year) for tracker in get_trackers()}

    # ...then add each entry's value onto its day.
    with open_db(filename) as con:
        rows = con.execute(f"SELECT tracker, date, value FROM {DB_TABLE}").fetchall()

    for tracker, entry_date, value in rows:
        entry_date = date.fromisoformat(entry_date)  # "2026-11-29" -> date object
        if entry_date.year != year:
            continue

        month_name = entry_date.strftime("%B").lower()  # e.g. "november"

        # Entries for a tracker missing from the trackers table still show up.
        if tracker not in data_in_months:
            data_in_months[tracker] = empty_year(year)

        # Add instead of overwrite, so two entries on the same day (e.g. lift
        # at 12:00 and 13:00) both count. Entries with no value count as 0.
        data_in_months[tracker][month_name][entry_date.day] += value or 0

    return data_in_months


# -----------------------------------------------------------------------------
# Building the page
# -----------------------------------------------------------------------------

def render_page(year=2026):
    """Build the full HTML page from what is currently in the database."""
    trackers = get_trackers()
    data_by_months = format_cells_by_months(year=year)
    today = date.today()

    # A tracker that has entries but no row in the trackers table (which
    # initialize_db normally prevents) is still drawn, in the default color.
    known = {tracker["name"] for tracker in trackers}
    for name in data_by_months:
        if name not in known:
            trackers.append({"name": name, "color": DEFAULT_COLOR, "icon": DEFAULT_ICON,
                             "rgb": hex_to_rgb(DEFAULT_COLOR), "entries": 0})

    # select_autoescape() makes Jinja escape anything it prints into the .html
    # template, so a tracker named "<b>" can't break the page.
    env = Environment(loader=FileSystemLoader("."), autoescape=select_autoescape())
    return env.get_template("kiro_template.html").render(
        year=year,
        trackers=trackers,
        data_by_months=data_by_months,
        color_presets=COLOR_PRESETS,
        icons=ICONS,
        default_icon=DEFAULT_ICON,
        # for the top boxes: today's totals, and today's date in words
        today_totals=get_day_totals(today.isoformat()),
        today_label=today.strftime("%A, %B ") + str(today.day),   # "Sunday, December 6"
    )


# -----------------------------------------------------------------------------
# Run directly (python3 app.py): log some test data and write a static
# snapshot of the page to kiro.html. For everyday use, run server.py instead.
# -----------------------------------------------------------------------------

if __name__ == "__main__":
    initialize_db()

    # Test data. log_metric replaces matching entries, so re-running is safe.
    log_metric("lift", "2026-12-05", time="12:00", value=1)
    log_metric("lift", "2026-12-05", time="13:00", value=1)
    log_metric("swim", "2026-12-05", value=1)
    log_metric("run", "2026-01-01", value=1)
    log_metric("lift", "2026-12-06", time="12:00", value=1)
    log_metric("weight", "2026-12-04", value=1)  # new trackers get DEFAULT_COLOR

    print(format_cells_by_months())

    # Write the snapshot. It shows the data, but clicking won't save anything:
    # saving needs server.py running.
    with open("kiro.html", "w", encoding="utf-8") as file:
        file.write(render_page())
    remove_empty_lines("kiro.html")

    print_db()
