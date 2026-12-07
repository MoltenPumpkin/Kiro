"""
wizard.py: turn an uploaded file into activities for the import wizard.

An activity:
    {"external_id": "9001", "type": "Run", "name": "Morning run",
     "date": "2026-12-01", "distance_m": 5200, "duration_s": 1800}
"""

from datetime import datetime  # noqa: F401  (you'll need it)

import formats  # noqa: F401  (you'll need it)

STRAVA_HEADER = {"Activity ID", "Activity Date", "Activity Type"}


def parse_date(text):
    """"2026-12-01", "2026-12-01 07:00:00" or "Dec 1, 2026, 7:00:00 AM" -> "2026-12-01"; else None."""
    # TODO
    return None


def number(text):
    """"1,234.5" -> 1234.5; None if it isn't a number."""
    # TODO
    return None


def strava_activities(header, rows):
    """An activity for each row of a Strava activities.csv that has an ID and a date."""
    # TODO
    return []


def gpx_activity(filename, text):
    """One activity from a GPX file. ValueError if it has no times."""
    # TODO
    raise ValueError("gpx_activity isn't written yet")


def read_activities(filename, data):
    """{"source", "activities"} from an uploaded file's name and bytes. ValueError if unusable."""
    # TODO
    raise ValueError("read_activities isn't written yet")
