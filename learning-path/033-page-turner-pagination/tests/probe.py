"""
probe.py: lets the example cases run steps on a fresh library database.

play(steps) creates an empty in-memory database, runs create_tables, adds
the 12 SAMPLE books, then runs each step: [function name, keyword args].
For example ["search", {"author": "Ursula K. Le Guin"}] calls
search(con, author="Ursula K. Le Guin"). It returns one result per step, or
{"error": "ErrorName"} for a step that raised an exception.
"""

import json
import sqlite3

import library

SAMPLE = [
    ("A Wizard of Earthsea", "Ursula K. Le Guin", 1968),
    ("The Left Hand of Darkness", "Ursula K. Le Guin", 1969),
    ("The Dispossessed", "Ursula K. Le Guin", 1974),
    ("Kindred", "Octavia E. Butler", 1979),
    ("Parable of the Sower", "Octavia E. Butler", 1993),
    ("Dune", "Frank Herbert", 1965),
    ("Foundation", "Isaac Asimov", 1951),
    ("I, Robot", "Isaac Asimov", 1950),
    ("Neuromancer", "William Gibson", 1984),
    ("Hyperion", "Dan Simmons", 1989),
    ("The Fifth Season", "N. K. Jemisin", 2015),
    ("Ancillary Justice", "Ann Leckie", 2013),
]


def play(steps, sample=True):
    con = sqlite3.connect(":memory:")
    library.create_tables(con)
    if sample:
        for title, author, year in SAMPLE:
            library.add_book(con, title, author, year)
    results = []
    for name, kwargs in steps:
        try:
            results.append(json.loads(json.dumps(getattr(library, name)(con, **kwargs))))
        except Exception as error:
            results.append({"error": type(error).__name__})
    con.close()
    return results
