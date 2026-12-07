"""
wizard.py: turn an uploaded file into activities for the import wizard.

An activity:
    {"external_id": "9001", "type": "Run", "name": "Morning run",
     "date": "2026-12-01", "distance_m": 5200, "duration_s": 1800}
"""

from datetime import datetime

import formats

STRAVA_HEADER = {"Activity ID", "Activity Date", "Activity Type"}
DATE_FORMATS = ("%Y-%m-%d", "%Y-%m-%d %H:%M:%S", "%b %d, %Y, %I:%M:%S %p")


def parse_date(text):
    """"2026-12-01", "2026-12-01 07:00:00" or "Dec 1, 2026, 7:00:00 AM" -> "2026-12-01"; else None."""
    for pattern in DATE_FORMATS:
        try:
            return datetime.strptime(text.strip(), pattern).date().isoformat()
        except ValueError:
            continue
    return None


def number(text):
    """"1,234.5" -> 1234.5; None if it isn't a number."""
    try:
        return float(text.strip().replace(",", ""))
    except ValueError:
        return None


def strava_activities(header, rows):
    """An activity for each row of a Strava activities.csv that has an ID and a date."""
    index = {name: i for i, name in enumerate(header)}

    def cell(row, name):
        i = index.get(name)
        return row[i].strip() if i is not None and i < len(row) else ""

    activities = []
    for row in rows:
        external_id = cell(row, "Activity ID")
        date = parse_date(cell(row, "Activity Date"))
        if not external_id or date is None:
            continue
        km = number(cell(row, "Distance"))
        seconds = number(cell(row, "Elapsed Time"))
        activities.append({
            "external_id": external_id,
            "type": cell(row, "Activity Type") or "Activity",
            "name": cell(row, "Activity Name"),
            "date": date,
            "distance_m": None if km is None else round(km * 1000),
            "duration_s": None if seconds is None else int(seconds),
        })
    return activities


def gpx_activity(filename, text):
    """One activity from a GPX file. ValueError if it has no times."""
    track = formats.read_track(text)
    times = [point["time"] for point in track["points"] if point["time"]]
    if not times:
        raise ValueError(f"{filename} has no times in it.")
    return {
        "external_id": f"gpx-{times[0]}",
        "type": track["type"] or "Activity",
        "name": track["name"] or filename,
        "date": times[0][:10],
        "distance_m": round(formats.total_distance(track["points"])),
        "duration_s": formats.duration(track["points"]),
    }


def read_zip(data):
    archive = formats.open_zip(data)
    formats.check_size(archive)
    names = sorted(info.filename for info in archive.infolist() if not info.is_dir())
    for inner in names:
        if inner.lower().endswith("activities.csv"):
            return read_activities("activities.csv", archive.read(inner))
    tracks = [inner for inner in names if inner.lower().endswith(".gpx")]
    if not tracks:
        raise ValueError("No activities.csv or GPX files in this zip.")
    activities = []
    for inner in tracks:
        try:
            activities.append(gpx_activity(inner, formats.decode(archive.read(inner))))
        except ValueError:
            continue                          # skip a broken file, keep the rest
    return {"source": "gpx", "activities": activities}


def read_activities(filename, data):
    """{"source", "activities"} from an uploaded file's name and bytes. ValueError if unusable."""
    name = filename.lower()
    if name.endswith(".csv"):
        header, rows = formats.read_table(formats.decode(data))
        if not STRAVA_HEADER <= set(header):
            raise ValueError("This CSV isn't a Strava export (it needs Activity ID, Activity Date and Activity Type).")
        found = {"source": "strava", "activities": strava_activities(header, rows)}
    elif name.endswith(".gpx"):
        found = {"source": "gpx", "activities": [gpx_activity(filename, formats.decode(data))]}
    elif name.endswith(".zip"):
        found = read_zip(data)
    else:
        raise ValueError("Use a CSV, GPX or ZIP file.")
    if not found["activities"]:
        raise ValueError("No activities found in this file.")
    return found
