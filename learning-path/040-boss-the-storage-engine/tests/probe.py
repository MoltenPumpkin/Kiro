"""
probe.py: lets the example cases run steps on a fresh mini-Kiro database.

play(steps, old=False) creates an in-memory database (with old=True, first
an OLD layout: a metrics table without the aggregate column, holding Water
and Weight), runs set_up, then runs each step: [function name, arg, ...].
If a step's last item is a dictionary, it's passed as keyword arguments:
["entries", {"metric": "Water"}] calls entries(con, metric="Water").

It returns one result per step, or {"error": "ErrorName"} for a step that
raised an exception.
"""

import json
import sqlite3

import storage


def play(steps, old=False):
    con = sqlite3.connect(":memory:")
    if old:
        con.execute("CREATE TABLE metrics (name TEXT PRIMARY KEY, kind TEXT NOT NULL DEFAULT 'count')")
        con.execute("INSERT INTO metrics (name, kind) VALUES ('Water', 'count'), ('Weight', 'number')")
        con.commit()
    storage.set_up(con)
    results = []
    for name, *args in steps:
        kwargs = args.pop() if args and isinstance(args[-1], dict) else {}
        try:
            results.append(json.loads(json.dumps(getattr(storage, name)(con, *args, **kwargs))))
        except Exception as error:
            results.append({"error": type(error).__name__})
    con.close()
    return results
