"""
===============================================================================
 backend/importers.py  -  bringing in data from other apps and files
===============================================================================

 Importing is two steps, so nothing is saved until you've checked it:

   1. preview(filename, bytes)   reads the file and says what's in it
   2. commit_activities(...)     saves it, using the choices made on the
      commit_table(...)          Import page
      commit_backup(...)

 What can be read
 ----------------
   Strava    the bulk export (export_123.zip, or the activities.csv in it)
             or an account sync (see strava.py)
   Garmin    the Activities list exported from Garmin Connect as CSV
   GPX, TCX  single workout files; Strava, Garmin, Apple Watch apps,
             Wahoo, Coros, Polar ... can all export these. A .zip full of
             them works too.
   CSV       any spreadsheet with a date column (plus a value, time, notes
             or metric-name column if it has them)
   Kiro      a backup made with "Export JSON" on the Entries page
   (FIT files are not supported yet: export GPX or TCX instead.)

 Activities
 ----------
 Workout files all become the same shape of dictionary, an "activity":

     {"external_id": "1234567", "type": "Run", "name": "Morning Run",
      "date": "2026-12-05", "time": "07:01:22",
      "duration_s": 1834, "distance_m": 5012.3, "elevation_m": 41,
      "calories": 412, "avg_hr": 151}

 On the Import page each activity type (Run, Ride, Swim ...) is pointed at
 a metric, along with which number to log (a FIELD: distance, time, count
 ...). Those choices are saved as import rules, so the next import or sync
 from the same source just works. Re-importing the same activities updates
 them instead of adding copies, thanks to their external_id.
===============================================================================
"""

import csv
import io
import json
import math
import re
import sqlite3
import zipfile
import xml.etree.ElementTree as ElementTree
from collections import Counter
from datetime import datetime, timezone

from . import store
from .db import open_db, dump_json, DEFAULT_COLOR


# -----------------------------------------------------------------------------
# Fields: which number of an activity gets logged
# -----------------------------------------------------------------------------

# field name -> (label for the page, unit, function that reads it)
FIELDS = {
    "count":        ("Count (1 per activity)", "",     lambda a: 1),
    "distance_km":  ("Distance (km)",          "km",   lambda a: scaled(a.get("distance_m"), 1 / 1000)),
    "distance_mi":  ("Distance (mi)",          "mi",   lambda a: scaled(a.get("distance_m"), 1 / 1609.344)),
    "duration_min": ("Time (minutes)",         "min",  lambda a: scaled(a.get("duration_s"), 1 / 60)),
    "duration_h":   ("Time (hours)",           "h",    lambda a: scaled(a.get("duration_s"), 1 / 3600)),
    "calories":     ("Calories",               "kcal", lambda a: a.get("calories")),
    "elevation_m":  ("Elevation gain (m)",     "m",    lambda a: a.get("elevation_m")),
}


def scaled(value, factor):
    """Multiply, keeping None as None, rounded to 3 decimals."""
    return None if value is None else round(value * factor, 3)


def field_value(activity, field):
    """The number to log for an activity, or None if it doesn't have it."""
    if field not in FIELDS:
        raise ValueError(f"unknown field {field!r}")
    return FIELDS[field][2](activity)


# The keys of an activity worth keeping in the entry's data column.
ACTIVITY_KEYS = ("type", "name", "duration_s", "distance_m", "elevation_m", "calories", "avg_hr")


# -----------------------------------------------------------------------------
# Activity types: different apps name the same sport differently
# -----------------------------------------------------------------------------

# Spellings from Strava, Garmin and GPX/TCX files (lowercase, letters only)
# mapped to one name. Anything not listed keeps its own name.
TYPE_ALIASES = {
    "run": "Run", "running": "Run", "trailrun": "Run", "trailrunning": "Run",
    "treadmillrunning": "Run", "virtualrun": "Run", "streetrunning": "Run",
    "ride": "Ride", "cycling": "Ride", "biking": "Ride", "roadcycling": "Ride",
    "roadbiking": "Ride", "mountainbiking": "Ride", "mountainbikeride": "Ride",
    "gravelride": "Ride", "gravelcycling": "Ride", "virtualride": "Ride",
    "indoorcycling": "Ride", "ebikeride": "Ride",
    "swim": "Swim", "swimming": "Swim", "poolswim": "Swim", "poolswimming": "Swim",
    "lapswimming": "Swim", "openwaterswimming": "Swim",
    "walk": "Walk", "walking": "Walk",
    "hike": "Hike", "hiking": "Hike",
    "weighttraining": "Strength", "strengthtraining": "Strength", "strength": "Strength",
    "yoga": "Yoga", "workout": "Workout", "other": "Workout",
}


def normalize_type(text):
    """'running' -> 'Run', 'Road Cycling' -> 'Ride', 'Kayaking' -> 'Kayaking'."""
    text = (text or "").strip()
    key = re.sub(r"[^a-z]", "", text.lower())
    if key in TYPE_ALIASES:
        return TYPE_ALIASES[key]
    return text[:1].upper() + text[1:] if text else "Activity"


# Metric names that probably mean each type, for suggesting a mapping.
TYPE_SYNONYMS = {
    "Run": ("run", "running", "runs"),
    "Ride": ("ride", "bike", "cycling", "cycle", "rides"),
    "Swim": ("swim", "swimming"),
    "Strength": ("lift", "gym", "strength", "weights", "lifting"),
    "Walk": ("walk", "walking", "steps"),
    "Hike": ("hike", "hiking"),
    "Yoga": ("yoga",),
}

# Colors and icons for metrics created by an import.
TYPE_STYLE = {
    "Run": ("#13e67b", "pulse"), "Ride": ("#f5c518", "bike"), "Swim": ("#4093e4", "waves"),
    "Strength": ("#ed1c24", "dumbbell"), "Walk": ("#a259ff", "steps"),
    "Hike": ("#ff8a1f", "mountain"), "Yoga": ("#ff5fa2", "lotus"),
}

# Units that point at a field, for metrics that already exist.
UNIT_FIELDS = {"km": "distance_km", "mi": "distance_mi", "min": "duration_min",
               "minutes": "duration_min", "h": "duration_h", "hours": "duration_h",
               "kcal": "calories", "cal": "calories", "m": "elevation_m"}


def suggest(activity_type, activities, trackers):
    """
    A first guess at where an activity type should go: a metric that seems
    to match, or a new metric. The Import page shows it for you to change.
    """
    names = {tracker["name"]: tracker for tracker in trackers}
    for candidate in TYPE_SYNONYMS.get(activity_type, ()) + (activity_type.lower(),):
        if candidate in names:
            field = UNIT_FIELDS.get(names[candidate]["unit"].lower(), "count")
            return {"tracker": candidate, "field": field}

    # Nothing matches: suggest a new metric logging distance if these
    # activities have one, otherwise time.
    has_distance = any(a.get("distance_m") for a in activities)
    field = "distance_km" if has_distance else "duration_min"
    color, icon = TYPE_STYLE.get(activity_type, (DEFAULT_COLOR, "pulse"))
    return {
        "tracker": re.sub(r"[^a-z0-9 _-]", "", activity_type.lower())[:40] or "activity",
        "field": field,
        "create": {"kind": "number", "unit": FIELDS[field][1], "color": color, "icon": icon,
                   "settings": {"aggregate": "sum"}},
    }


# -----------------------------------------------------------------------------
# Reading text: dates, times, numbers
# -----------------------------------------------------------------------------

# Date (and date-time) layouts tried in order. Day-first or month-first
# layouts are added depending on the date_order choice.
COMMON_FORMATS = [
    "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d",
    "%Y/%m/%d %H:%M:%S", "%Y/%m/%d %H:%M", "%Y/%m/%d",
    "%b %d, %Y, %I:%M:%S %p", "%b %d, %Y %I:%M:%S %p", "%b %d, %Y, %I:%M %p",
    "%b %d, %Y", "%B %d, %Y", "%d %b %Y", "%d %B %Y", "%a, %d %b %Y",
]
MONTH_FIRST = ["%m/%d/%Y %H:%M:%S", "%m/%d/%Y %H:%M", "%m/%d/%Y %I:%M:%S %p",
               "%m/%d/%Y %I:%M %p", "%m/%d/%Y", "%m/%d/%y", "%m-%d-%Y"]
DAY_FIRST = ["%d/%m/%Y %H:%M:%S", "%d/%m/%Y %H:%M", "%d/%m/%Y", "%d/%m/%y",
             "%d.%m.%Y %H:%M:%S", "%d.%m.%Y %H:%M", "%d.%m.%Y", "%d-%m-%Y"]


def to_local(moment):
    """A time with a time zone (e.g. UTC) -> this computer's local time, no zone."""
    if moment.tzinfo is not None:
        moment = moment.astimezone().replace(tzinfo=None)
    return moment


def parse_when(text, date_order="mdy", utc=False):
    """
    Read a date or date-time in any common layout. Returns (date, time) as
    ('YYYY-MM-DD', 'HH:MM:SS' or '') or None if it can't be read. utc=True
    means the text is in UTC and is moved to local time (Strava's CSV).
    """
    text = (text or "").strip()
    if not text:
        return None

    # ISO 8601 first: 2026-12-05, 2026-12-05T07:01:22Z, ...+01:00
    try:
        moment = datetime.fromisoformat(text.replace("Z", "+00:00"))
        has_time = len(text) > 10
    except ValueError:
        moment = None
        middle = MONTH_FIRST + DAY_FIRST if date_order == "mdy" else DAY_FIRST + MONTH_FIRST
        for layout in COMMON_FORMATS + middle:
            try:
                moment = datetime.strptime(text, layout)
                has_time = "%H" in layout or "%I" in layout
                break
            except ValueError:
                continue
    if moment is None:
        return None

    if utc and moment.tzinfo is None:
        moment = moment.replace(tzinfo=timezone.utc)
    moment = to_local(moment)
    return moment.date().isoformat(), moment.strftime("%H:%M:%S") if has_time else ""


def parse_time(text):
    """'7:05', '07:05:30', '7:05 PM' -> 'HH:MM[:SS]', or '' if unreadable."""
    text = (text or "").strip()
    for layout, out in (("%H:%M:%S", "%H:%M:%S"), ("%H:%M", "%H:%M"),
                        ("%I:%M %p", "%H:%M"), ("%I:%M:%S %p", "%H:%M:%S")):
        try:
            return datetime.strptime(text, layout).strftime(out)
        except ValueError:
            continue
    return ""


def parse_number(text):
    """'1,234.5' -> 1234.5, '80.5 kg' -> 80.5, '' or '--' -> None."""
    if text is None:
        return None
    if isinstance(text, (int, float)):
        return float(text)
    match = re.search(r"-?\d+(?:\.\d+)?", str(text).replace(",", ""))
    return float(match.group()) if match else None


def parse_duration(text):
    """'01:02:03' -> 3723 seconds, '45:12' -> 2712, '1834' -> 1834."""
    text = (text or "").strip()
    if ":" in text:
        seconds = 0.0
        for part in text.split(":"):
            number = parse_number(part)
            if number is None:
                return None
            seconds = seconds * 60 + number
        return seconds
    return parse_number(text)


YES = {"yes", "y", "true", "t", "done", "x", "1", "✓", "✔"}
NO = {"no", "n", "false", "f", "0", "-"}


def parse_value(text, kind):
    """A cell's value for a metric of this kind (yes/no words for booleans)."""
    word = str(text or "").strip().lower()
    if kind == "boolean":
        if word in YES:
            return 1.0
        if word in NO:
            return 0.0
    return parse_number(text)


def decode(data):
    """File bytes -> text. Handles the byte-order mark Excel likes to add."""
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("latin-1")


# -----------------------------------------------------------------------------
# Step 1: preview
# -----------------------------------------------------------------------------

MAX_UNZIPPED = 500 * 1024 * 1024     # refuse zips that unpack to more than 500 MB


def preview(filename, data):
    """
    Read an uploaded file and describe it for the Import page. Returns one of:

      {"kind": "activities", ...}  workouts, with their types to map
      {"kind": "table", ...}       a general spreadsheet, to pick columns for
      {"kind": "backup", ...}      a Kiro backup

    Raises ValueError with a readable message for files it can't use.
    """
    name = filename.lower()
    if name.endswith(".zip"):
        return preview_zip(filename, data)
    if name.endswith(".csv") or name.endswith(".txt"):
        return preview_csv(filename, decode(data))
    if name.endswith(".gpx") or name.endswith(".tcx"):
        source, activity = parse_workout_file(filename, data)
        return activities_preview(source, name.rsplit(".", 1)[1], filename, [activity])
    if name.endswith(".json"):
        return preview_backup(filename, data)
    if name.endswith(".fit") or name.endswith(".fit.gz"):
        raise ValueError("FIT files aren't supported yet. Export the activity as GPX or TCX instead.")
    raise ValueError("Unsupported file. Use CSV, GPX, TCX, ZIP or a Kiro JSON backup.")


def activities_preview(source, file_format, filename, activities):
    """Build the preview for a list of activities: what's there and a mapping guess."""
    activities = [a for a in activities if a]
    if not activities:
        raise ValueError("No activities found in this file.")

    trackers = store.list_trackers()
    with open_db() as con:
        rules = store.get_rules(con, source)

    by_type = {}
    for activity in activities:
        by_type.setdefault(activity["type"], []).append(activity)

    types = []
    for activity_type, group in sorted(by_type.items(), key=lambda item: -len(item[1])):
        saved = rules.get(activity_type)
        types.append({
            "type": activity_type,
            "count": len(group),
            "first": min(a["date"] for a in group),
            "last": max(a["date"] for a in group),
            # A saved rule wins over a guess; "saved" tells the page which it is.
            "mapping": saved or suggest(activity_type, group, trackers),
            "saved": saved is not None,
        })

    return {
        "kind": "activities",
        "source": source,
        "format": file_format,
        "filename": filename,
        "activities": activities,
        "types": types,
        "fields": {key: {"label": label, "unit": unit} for key, (label, unit, _) in FIELDS.items()},
    }


def preview_zip(filename, data):
    """A Strava bulk export (uses its activities.csv) or a zip of GPX/TCX files."""
    try:
        archive = zipfile.ZipFile(io.BytesIO(data))
    except zipfile.BadZipFile:
        raise ValueError("That zip file can't be opened.")
    if sum(info.file_size for info in archive.infolist()) > MAX_UNZIPPED:
        raise ValueError("That zip file is too big to unpack.")

    names = archive.namelist()
    for inner in names:
        if inner.lower().endswith("activities.csv"):
            return preview_csv(filename, decode(archive.read(inner)))

    activities, sources = [], Counter()
    for inner in names:
        if inner.lower().endswith((".gpx", ".tcx")):
            try:
                source, activity = parse_workout_file(inner, archive.read(inner))
            except ValueError:
                continue                     # skip broken files, keep the rest
            activities.append(activity)
            sources[source] += 1
    if not activities:
        raise ValueError("No activities.csv, GPX or TCX files found in this zip.")
    return activities_preview(sources.most_common(1)[0][0], "zip", filename, activities)


def preview_csv(filename, text):
    """A Strava or Garmin export, or any other spreadsheet."""
    rows = [row for row in csv.reader(io.StringIO(text)) if any(cell.strip() for cell in row)]
    if len(rows) < 2:
        raise ValueError("This CSV has no rows of data.")
    header, body = [cell.strip() for cell in rows[0]], rows[1:]

    if {"Activity ID", "Activity Date", "Activity Type"} <= set(header):
        return activities_preview("strava", "strava_csv", filename, parse_strava_csv(header, body))
    if {"Activity Type", "Date", "Title"} <= set(header):
        result = activities_preview("garmin", "garmin_csv", filename, parse_garmin_csv(header, body))
        # Garmin writes distances in your display units without saying which.
        result["ask_distance_unit"] = True
        return result

    return {
        "kind": "table",
        "format": "csv",
        "filename": filename,
        "headers": header,
        "rows": body,
        "guess": guess_columns(header, body),
    }


def preview_backup(filename, data):
    """A Kiro JSON backup."""
    try:
        backup = json.loads(decode(data))
    except ValueError:
        raise ValueError("That JSON file can't be read.")
    if not isinstance(backup, dict) or backup.get("app") != "kiro":
        raise ValueError("This JSON file isn't a Kiro backup.")
    return {
        "kind": "backup",
        "filename": filename,
        "backup": backup,
        "trackers": len(backup.get("trackers", [])),
        "entries": len(backup.get("entries", [])),
    }


def guess_columns(header, rows):
    """Guess which spreadsheet columns hold the date, time, value, notes and metric."""
    lower = [name.lower() for name in header]
    sample = rows[:20]

    def find(words):
        for index, name in enumerate(lower):
            if any(word in name for word in words):
                return index
        return None

    def readable(index, reader):
        cells = [row[index] for row in sample if index < len(row) and row[index].strip()]
        return cells and sum(1 for cell in cells if reader(cell) not in (None, "")) >= len(cells) * 0.8

    date_col = find(("date", "day", "timestamp"))
    if date_col is None:
        date_col = next((i for i in range(len(header)) if readable(i, parse_when)), None)

    time_col = find(("time",))
    if time_col == date_col or (time_col is not None and not readable(time_col, parse_time)):
        time_col = None

    tracker_col = find(("tracker", "metric", "habit", "category"))
    notes_col = find(("note", "comment", "description", "memo"))
    taken = {date_col, time_col, tracker_col, notes_col}
    value_col = find(("value", "amount", "count", "total", "weight", "score"))
    if value_col is None or value_col in taken:
        value_col = next((i for i in range(len(header))
                          if i not in taken and readable(i, parse_number)), None)

    return {"date": date_col, "time": time_col, "value": value_col,
            "notes": notes_col, "tracker": tracker_col}


# -----------------------------------------------------------------------------
# Reading each format into activities
# -----------------------------------------------------------------------------

def make_activity(external_id, activity_type, name, when, duration_s=None,
                  distance_m=None, elevation_m=None, calories=None, avg_hr=None):
    """Build an activity dictionary, or None if it has no usable date."""
    if not when:
        return None
    return {
        "external_id": str(external_id),
        "type": normalize_type(activity_type),
        "name": (name or "").strip() or None,
        "date": when[0],
        "time": when[1] or "00:00:00",
        "duration_s": duration_s,
        "distance_m": distance_m,
        "elevation_m": elevation_m,
        "calories": calories,
        "avg_hr": avg_hr,
    }


def columns(header):
    """{column name: [every index it appears at]}. Strava repeats some names."""
    found = {}
    for index, name in enumerate(header):
        found.setdefault(name, []).append(index)
    return found


def cell(row, indexes, which=0):
    """A row's cell for a column (the first, or which=-1 for the last copy)."""
    if not indexes:
        return ""
    index = indexes[which]
    return row[index] if index < len(row) else ""


def parse_strava_csv(header, rows):
    """
    Strava's activities.csv. Its "Activity Date" is in UTC. It repeats some
    column names: the first "Distance" is in km (or miles), the later one in
    meters, so the meters column is used when it's there.
    """
    col = columns(header)
    activities = []
    for row in rows:
        distance = cell(row, col.get("Distance"), -1)
        distance_m = parse_number(distance)
        if distance_m is not None and len(col.get("Distance", [])) < 2:
            distance_m *= 1000                     # only the km column exists
        moving = parse_number(cell(row, col.get("Moving Time")))
        activities.append(make_activity(
            cell(row, col.get("Activity ID")),
            cell(row, col.get("Activity Type")),
            cell(row, col.get("Activity Name")),
            parse_when(cell(row, col.get("Activity Date")), utc=True),
            duration_s=moving or parse_number(cell(row, col.get("Elapsed Time"))),
            distance_m=distance_m,
            elevation_m=parse_number(cell(row, col.get("Elevation Gain"))),
            calories=parse_number(cell(row, col.get("Calories"))),
            avg_hr=parse_number(cell(row, col.get("Average Heart Rate"))),
        ))
    return activities


def parse_garmin_csv(header, rows):
    """
    Garmin Connect's Activities export. Dates are local time. It has no
    activity ids, so the start time and type are used as one.
    """
    col = columns(header)
    activities = []
    for row in rows:
        when = parse_when(cell(row, col.get("Date")))
        activity_type = cell(row, col.get("Activity Type"))
        distance = parse_number(cell(row, col.get("Distance")))
        activities.append(make_activity(
            f"{when[0]}T{when[1]}-{normalize_type(activity_type)}" if when else "",
            activity_type,
            cell(row, col.get("Title")),
            when,
            duration_s=parse_duration(cell(row, col.get("Time"))),
            distance_m=None if distance is None else distance * 1000,
            elevation_m=parse_number(cell(row, col.get("Total Ascent"))),
            calories=parse_number(cell(row, col.get("Calories"))),
            avg_hr=parse_number(cell(row, col.get("Avg HR"))),
        ))
    return activities


def local_name(element):
    """An XML tag without its namespace: '{http://...}trkpt' -> 'trkpt'."""
    return element.tag.rsplit("}", 1)[-1]


def children(element, name):
    """Every element anywhere inside `element` with this tag name."""
    return [child for child in element.iter() if local_name(child) == name]


def child_text(element, name):
    """The text of the first element with this tag name inside, or ''."""
    found = children(element, name)
    return (found[0].text or "").strip() if found else ""


def guess_source(root):
    """'garmin' or 'strava' from a file's creator, otherwise 'file'."""
    creator = " ".join([root.get("creator", "")] + [child_text(root, "Name")]).lower()
    for source in ("garmin", "strava"):
        if source in creator:
            return source
    return "file"


def distance_between(lat1, lon1, lat2, lon2):
    """Meters between two GPS points (the haversine formula)."""
    radius = 6371000
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * radius * math.asin(math.sqrt(a))


def parse_workout_file(filename, data):
    """One GPX or TCX file -> (source, activity). Raises ValueError if unreadable."""
    try:
        root = ElementTree.fromstring(data)
    except ElementTree.ParseError:
        raise ValueError(f"{filename} isn't a valid GPX/TCX file.")
    if local_name(root) == "gpx":
        return guess_source(root), parse_gpx(root, filename)
    if local_name(root) == "TrainingCenterDatabase":
        return guess_source(root), parse_tcx(root, filename)
    raise ValueError(f"{filename} isn't a GPX or TCX file.")


def parse_gpx(root, filename):
    """A GPX track: start, time, distance and climb are worked out from its points."""
    points = []
    for point in children(root, "trkpt"):
        stamp = child_text(point, "time")
        moment = datetime.fromisoformat(stamp.replace("Z", "+00:00")) if stamp else None
        elevation = parse_number(child_text(point, "ele"))
        points.append((float(point.get("lat")), float(point.get("lon")), moment, elevation))
    timed = [p for p in points if p[2] is not None]
    if not timed:
        raise ValueError(f"{filename} has no timestamps.")

    distance = sum(distance_between(a[0], a[1], b[0], b[1]) for a, b in zip(points, points[1:]))
    heights = [p[3] for p in points if p[3] is not None]
    climb = sum(max(0, b - a) for a, b in zip(heights, heights[1:]))
    start, finish = timed[0][2], timed[-1][2]
    tracks = children(root, "trk")
    track = tracks[0] if tracks else root

    return make_activity(
        f"gpx-{start.isoformat()}", child_text(track, "type") or "Activity",
        child_text(track, "name") or filename.rsplit("/", 1)[-1],
        parse_when(start.isoformat()),
        duration_s=(finish - start).total_seconds(),
        distance_m=round(distance, 1),
        elevation_m=round(climb, 1) if heights else None,
    )


def parse_tcx(root, filename):
    """A TCX activity: the totals of its laps."""
    activities = children(root, "Activity")
    if not activities:
        raise ValueError(f"{filename} has no activity.")
    activity = activities[0]
    laps = children(activity, "Lap")

    def lap_sum(name):
        values = [parse_number(child_text(lap, name)) for lap in laps]
        values = [value for value in values if value is not None]
        return sum(values) if values else None

    heart = [parse_number(child_text(hr, "Value")) for hr in children(activity, "AverageHeartRateBpm")]
    heart = [value for value in heart if value is not None]
    heights = [parse_number(a.text) for a in children(activity, "AltitudeMeters")]
    heights = [value for value in heights if value is not None]
    start = child_text(activity, "Id")

    return make_activity(
        f"tcx-{start}", activity.get("Sport") or "Activity",
        child_text(activity, "Notes") or filename.rsplit("/", 1)[-1],
        parse_when(start),
        duration_s=lap_sum("TotalTimeSeconds"),
        distance_m=lap_sum("DistanceMeters"),
        elevation_m=round(sum(max(0, b - a) for a, b in zip(heights, heights[1:])), 1) if heights else None,
        calories=lap_sum("Calories"),
        avg_hr=round(sum(heart) / len(heart)) if heart else None,
    )


# -----------------------------------------------------------------------------
# Step 2: saving
# -----------------------------------------------------------------------------

DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")
TIME_PATTERN = re.compile(r"^\d{2}:\d{2}(:\d{2})?$")
NAME_PATTERN = re.compile(r"^[a-z0-9][a-z0-9 _-]{0,39}$")


def prepare_trackers(con, mapping):
    """
    Create the new metrics a mapping asks for, and check the others exist.
    `mapping` is {key: {"tracker": name, "create": {...} or missing}}.
    """
    existing = {row[0] for row in con.execute("SELECT name FROM trackers")}
    for rule in mapping.values():
        name = rule.get("tracker")
        if not name or name in existing:
            continue
        if not NAME_PATTERN.match(name):
            raise ValueError(f"metric name {name!r} must be lowercase letters, numbers, spaces, - or _")
        spec = rule.get("create")
        if spec is None:
            raise LookupError(f"no metric named {name!r}")
        store.create_tracker(
            name, color=spec.get("color", DEFAULT_COLOR), icon=spec.get("icon", "pulse"),
            kind=spec.get("kind", "number") if spec.get("kind") in store.KINDS else "number",
            unit=str(spec.get("unit", ""))[:12], settings=spec.get("settings"), con=con,
        )
        existing.add(name)


def save_activities(con, source, activities, mapping):
    """
    Save activities with an open connection; used by file imports and the
    Strava sync. `mapping` is {activity type: {"tracker", "field"}}.
    Activities already imported (same source and external_id) are updated.
    Returns {"added", "updated", "skipped"}.
    """
    counts = {"added": 0, "updated": 0, "skipped": 0}
    for activity in activities:
        rule = mapping.get(activity.get("type"))
        if not rule or not rule.get("tracker"):
            counts["skipped"] += 1                 # this type is set to "skip"
            continue
        if not (DATE_PATTERN.match(str(activity.get("date", "")))
                and TIME_PATTERN.match(str(activity.get("time", "")))):
            counts["skipped"] += 1
            continue
        value = field_value(activity, rule.get("field") or "count")
        if value is None:
            counts["skipped"] += 1                 # e.g. distance on a gym session
            continue

        data = {key: activity.get(key) for key in ACTIVITY_KEYS if activity.get(key) is not None}
        data["field"] = rule.get("field")
        fields = (rule["tracker"], activity["date"], activity["time"], value,
                  dump_json(data), activity.get("name"))
        existing = con.execute("SELECT id FROM metrics WHERE source = ? AND external_id = ?",
                               (source, str(activity["external_id"]))).fetchone()
        try:
            if existing:
                con.execute("""UPDATE metrics SET tracker = ?, date = ?, time = ?, value = ?,
                               data = ?, notes = ? WHERE id = ?""", fields + (existing[0],))
                counts["updated"] += 1
            else:
                con.execute("""INSERT INTO metrics (tracker, date, time, value, data, notes,
                               source, external_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                            fields + (source, str(activity["external_id"])))
                counts["added"] += 1
        except sqlite3.IntegrityError:
            # The metric already has an entry at this exact second, e.g. the
            # same workout imported from a different app.
            counts["skipped"] += 1
    return counts


def commit_activities(source, filename, activities, mapping, miles=False):
    """
    Save previewed activities. `mapping` is {activity type: {"tracker",
    "field", "create"?}}; a type with no tracker is skipped. miles=True
    means the file's distances are in miles (Garmin CSV in miles mode).
    The mapping is remembered for next time.
    """
    if miles:
        activities = [{**a, "distance_m": scaled(a.get("distance_m"), 1.609344)} for a in activities]
    with open_db() as con:
        prepare_trackers(con, mapping)
        counts = save_activities(con, source, activities, mapping)
        store.save_rules(con, source, mapping)
        store.record_import(con, source, filename, counts)
    return counts


def commit_table(filename, rows, columns, tracker=None, create=None, date_order="mdy"):
    """
    Save a general spreadsheet. `columns` gives the column numbers for
    "date" (required) and optionally "time", "value", "notes" and "tracker".
    Rows go into the metric named by their tracker column, or else into
    `tracker` (created from `create` if it doesn't exist yet).

    Rows for the same metric, date and time are combined first, the same
    way the metric combines a day's entries (its "aggregate" setting: added
    up for counts, averaged for numbers ...). Existing entries at the same
    date and time are overwritten.
    """
    def column(row, key):
        index = columns.get(key)
        return row[index].strip() if index is not None and index < len(row) else ""

    with open_db() as con:
        if tracker:
            prepare_trackers(con, {"fixed": {"tracker": tracker, "create": create}})
        kinds = {row[0]: row[1] for row in con.execute("SELECT name, kind FROM trackers")}
        how = {name: store.get_tracker(con, name)["settings"]["aggregate"] for name in kinds}

        combined, skipped = {}, 0
        for row in rows:
            name = column(row, "tracker").lower() if columns.get("tracker") is not None else tracker
            when = parse_when(column(row, "date"), date_order)
            if not name or not when or not NAME_PATTERN.match(name):
                skipped += 1
                continue
            if name not in kinds:                # a new metric named in the file
                store.create_tracker(name, con=con)
                kinds[name], how[name] = "count", "sum"
            time = parse_time(column(row, "time")) if columns.get("time") is not None else when[1]
            value = parse_value(column(row, "value"), kinds[name]) if columns.get("value") is not None else 1.0
            key = (name, when[0], time or "")
            values, notes = combined.get(key, ([], None))
            values.append(value)
            combined[key] = (values, column(row, "notes") or notes)

        counts = {"added": 0, "updated": 0, "skipped": skipped}
        for (name, day, time), (values, notes) in combined.items():
            numbers = [v for v in values if v is not None]
            value = store.aggregate(numbers, how[name])
            # A yes/no metric only stores the "yes" days: "no" is the default
            # for any day without an entry, so "no" rows need nothing saved.
            if kinds[name] == "boolean" and not value:
                counts["skipped"] += 1
                continue
            existing = con.execute("SELECT id FROM metrics WHERE tracker = ? AND date = ? AND time = ?",
                                   (name, day, time)).fetchone()
            if existing:
                con.execute("UPDATE metrics SET value = ?, notes = COALESCE(?, notes) WHERE id = ?",
                            (value, notes, existing[0]))
                counts["updated"] += 1
            else:
                con.execute("""INSERT INTO metrics (tracker, date, time, value, notes, source)
                               VALUES (?, ?, ?, ?, ?, 'csv')""", (name, day, time, value, notes))
                counts["added"] += 1
        store.record_import(con, "csv", filename, counts)
    return counts


def commit_backup(filename, backup):
    """
    Restore a Kiro backup. Metrics that don't exist are created; entries are
    added, or overwrite the entry at the same metric, date and time.
    """
    counts = {"added": 0, "updated": 0, "skipped": 0}
    with open_db() as con:
        for tracker in backup.get("trackers", []):
            name = str(tracker.get("name", ""))
            if not NAME_PATTERN.match(name):
                continue
            con.execute(
                """INSERT OR IGNORE INTO trackers (name, color, icon, kind, unit, settings)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (name, tracker.get("color") or DEFAULT_COLOR, tracker.get("icon") or "check",
                 tracker.get("kind") if tracker.get("kind") in store.KINDS else "count",
                 tracker.get("unit") or "", dump_json(tracker.get("settings") or {})),
            )
        known = {row[0] for row in con.execute("SELECT name FROM trackers")}

        for entry in backup.get("entries", []):
            name, day, time = entry.get("tracker"), str(entry.get("date", "")), entry.get("time") or ""
            if name not in known or not DATE_PATTERN.match(day):
                counts["skipped"] += 1
                continue
            existing = con.execute("SELECT id FROM metrics WHERE tracker = ? AND date = ? AND time = ?",
                                   (name, day, time)).fetchone()
            values = (parse_number(entry.get("value")), dump_json(entry.get("data")), entry.get("notes"),
                      entry.get("source") or "manual", entry.get("external_id"))
            try:
                if existing:
                    con.execute("""UPDATE metrics SET value = ?, data = ?, notes = ?, source = ?,
                                   external_id = ? WHERE id = ?""", values + (existing[0],))
                    counts["updated"] += 1
                else:
                    con.execute("""INSERT INTO metrics (tracker, date, time, value, data, notes,
                                   source, external_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                                (name, day, time) + values)
                    counts["added"] += 1
            except sqlite3.IntegrityError:
                counts["skipped"] += 1
        store.record_import(con, "backup", filename, counts)
    return counts
