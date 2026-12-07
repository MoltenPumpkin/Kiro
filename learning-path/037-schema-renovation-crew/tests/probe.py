"""
probe.py: lets the example cases run several steps on one fresh database.

play(steps) creates an empty in-memory SQLite database, calls the module's
setup function on it, then runs each step in order. A step is a list: the
function's name, then its arguments, e.g. ["enroll", "Ada", 7]. The
connection is always passed first, so that step calls enroll(con, "Ada", 7).

It returns one result per step: what the function returned (tuples become
lists), or {"error": "ErrorName"} if it raised an exception.
"""

import importlib
import json
import sqlite3

MODULE = "migrate"
SETUP = "create_old_layout"


def plain(value):
    return json.loads(json.dumps(value, default=str))


def play(steps):
    module = importlib.import_module(MODULE)
    con = sqlite3.connect(":memory:")
    getattr(module, SETUP)(con)
    results = []
    for name, *args in steps:
        try:
            results.append(plain(getattr(module, name)(con, *args)))
        except Exception as error:
            results.append({"error": type(error).__name__})
    con.close()
    return results
