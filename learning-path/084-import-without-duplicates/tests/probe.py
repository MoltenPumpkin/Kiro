"""
probe.py: runs steps on a fresh in-memory database for the example cases.

play(steps) creates an empty database, runs set_up, then each step:
  [function name, arg, ...]   calls importer.<function>(con, arg, ...)
  ["rows"]                    every entry as [metric, date, value, source, external_id]
It returns one result per step, or {"error": "ErrorName"} for a step that
raised an exception.

In the arguments, "SAMPLE" stands for the 5 sample activities below,
"LATER" for a later export of the same account (one run changed, one new),
and "MAP" for the usual mapping (runs and rides to metrics, swims skipped).
"""

import json
import sqlite3

import harness  # noqa: F401  (lets `import importer` find the code being checked)
import importer

SAMPLE = [
    {"external_id": "9001", "type": "Run", "date": "2026-12-01", "distance_m": 5200, "duration_s": 1800},
    {"external_id": "9002", "type": "Ride", "date": "2026-12-02", "distance_m": 21000, "duration_s": 3000},
    {"external_id": "9003", "type": "Run", "date": "2026-12-04", "distance_m": 8000, "duration_s": 2700},
    {"external_id": "9004", "type": "Swim", "date": "2026-12-05", "distance_m": 1000, "duration_s": 1500},
    {"external_id": "9005", "type": "Run", "date": "2026-12-06", "distance_m": 3100, "duration_s": 1100},
]
LATER = SAMPLE[:2] + [dict(SAMPLE[2], distance_m=8400)] + SAMPLE[3:] + [
    {"external_id": "9006", "type": "Ride", "date": "2026-12-07", "distance_m": 15000, "duration_s": 2400},
]
MAP = {
    "Run": {"metric": "running", "field": "distance_km"},
    "Ride": {"metric": "cycling", "field": "minutes"},
    "Swim": {"metric": None},
}
NAMES = {"SAMPLE": SAMPLE, "LATER": LATER, "MAP": MAP}


def play(steps):
    con = sqlite3.connect(":memory:")
    importer.set_up(con)
    results = []
    for name, *args in steps:
        args = [NAMES.get(arg, arg) if isinstance(arg, str) else arg for arg in args]
        try:
            if name == "rows":
                result = con.execute(
                    "SELECT metric, date, value, source, external_id FROM entries ORDER BY id").fetchall()
            else:
                result = getattr(importer, name)(con, *args)
            results.append(json.loads(json.dumps(result)))
        except Exception as error:
            results.append({"error": type(error).__name__})
    con.close()
    return results
