import sqlite3
import json
import datetime
import calendar
from datetime import date, timedelta
from jinja2 import Environment, FileSystemLoader, select_autoescape

DB_FILE = "my_data.db"
DB_TABLE = "metrics"

def initialize_db():
    con = sqlite3.connect(DB_FILE)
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
    con.commit()
    con.close()

def log_metric(tracker, date, value=None, data=None, time=None, notes=None):
    con = sqlite3.connect(DB_FILE)
    con.execute(f'''
        INSERT INTO {DB_TABLE} (tracker, date, time, value, data, notes)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT (tracker, date, time) DO UPDATE SET
            value = excluded.value,
            data  = excluded.data,
            notes = excluded.notes
    ''', (tracker, date, time or "", value, data, notes))
    con.commit()
    con.close()

# claude
def print_db(filename=DB_FILE, max_width=60):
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

# claude
def remove_empty_lines(filename):
    with open(filename, "r") as file:
        lines = file.readlines()

    with open(filename, "w") as file:
        for line in lines:
            if line.strip() != "":
                file.write(line)

def empty_year(year, base_value=0.0):
    """Every month of the year, with every day set to 0.0."""
    months = {}
    for month_num in range(1, 13):
        month_name = date(year, month_num, 1).strftime("%B").lower()
        days_in_month = calendar.monthrange(year, month_num)[1]  # handles leap years

        months[month_name] = {}
        for day in range(1, days_in_month + 1):
            months[month_name][day] = base_value
    return months

def format_cells_by_months(filename=DB_FILE, year=2026):
    data_in_months = {}

    conn = sqlite3.connect(filename)
    cur = conn.cursor()

    for row in cur.execute(f"SELECT * FROM {DB_TABLE}"):
        data_name = row[1]
        entry_date = date.fromisoformat(row[2])  # "2026-11-29" -> date object
        value = row[4]

        month_string = entry_date.strftime("%B").lower()
        day_int = entry_date.strftime("%B").lower()

        if entry_date.year != year:
            continue

        if data_name not in data_in_months:
            data_in_months[data_name] = empty_year(year)

        if month_string not in data_in_months[data_name]:
            data_in_months[data_name][month_string] = {}

        # add instead of overwrite, so two entries on the same day (e.g. lift at
        # 12:00 and 13:00) both count
        data_in_months[data_name][day_int][entry_date.day] += value or 0
        
    conn.close()

    return data_in_months


COLORS_DIC = {
    "RED": "rgb(237, 28, 36)", #ed1c24
    "RED2": "rgb(237, 28, 36, .35)",
    "RED3": "rgb(237, 28, 36, .15)",

    "BLUE": "rgb(64, 147, 228)", #4093e4
    "BLUE2": "rgb(64, 147, 228, .35)",
    "BLUE3": "rgb(64, 147, 228, .15)",

    "GREEN": "rgb(19, 230, 123)", #13e67b
    "GREEN2": "rgb(19, 230, 123, .35)",
    "GREEN3": "rgb(19, 230, 123, .15)"
}

METRIC_DIC = {
    "lift": {"color_primary": "RED"},
    "swim": {"color_primary": "BLUE"},
    "run": {"color_primary": "GREEN"},
}

DATA_CONSTANTS = {
    "COLORS": COLORS_DIC,
    "METRICS": METRIC_DIC
}

def render_page(year=2026):
    """Build the full HTML page from what is currently in the database."""
    env = Environment(loader=FileSystemLoader("."), autoescape=select_autoescape())
    return env.get_template("kiro_template.html").render(
        data_by_months=format_cells_by_months(year=year),
        colors=COLORS_DIC,
        data_constants=DATA_CONSTANTS
    )

if __name__ == "__main__":
    initialize_db()

    log_metric("lift", "2026-12-05", time="12:00", value=1)
    log_metric("lift", "2026-12-05", time="13:00", value=1)
    log_metric("swim", "2026-12-05", value=1)
    log_metric("run", "2026-01-01", value=1)

    log_metric("lift", "2026-12-06", time="12:00", value=1)

    # trackers missing from METRIC_DIC now fall back to a default color
    log_metric("weight", "2026-12-04", value=1)

    my_data_by_months = format_cells_by_months()
    print(my_data_by_months)

    # insert into html template

    html = render_page()

    with open("kiro.html", "w", encoding="utf-8") as file:
        file.write(html)

    remove_empty_lines("kiro.html")

    print_db()


    