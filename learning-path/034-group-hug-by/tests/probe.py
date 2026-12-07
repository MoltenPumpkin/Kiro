"""
probe.py: lets the example cases run steps on a fresh club database.

play(steps, visits) creates an empty in-memory database, runs create_tables,
adds `visits` (default: the 10 SAMPLE visits), then runs each step:
[function name, arg, ...]. It returns one result per step, or
{"error": "ErrorName"} for a step that raised an exception.
"""

import json
import sqlite3

import club

SAMPLE = [
    ["Ana", "2026-11-28", 60],
    ["Bo", "2026-11-28", 45],
    ["Ana", "2026-11-30", 90],
    ["Cy", "2026-12-01", 30],
    ["Ana", "2026-12-01", 30],
    ["Bo", "2026-12-01", 120],
    ["Di", "2026-12-03", 15],
    ["Ana", "2026-12-05", 75],
    ["Bo", "2026-12-06", 60],
    ["Cy", "2026-12-06", 40],
]


def play(steps, visits=None):
    con = sqlite3.connect(":memory:")
    club.create_tables(con)
    for member, day, minutes in SAMPLE if visits is None else visits:
        club.add_visit(con, member, day, minutes)
    results = []
    for name, *args in steps:
        try:
            results.append(json.loads(json.dumps(getattr(club, name)(con, *args))))
        except Exception as error:
            results.append({"error": type(error).__name__})
    con.close()
    return results
