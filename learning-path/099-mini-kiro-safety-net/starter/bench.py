"""
bench.py: how long does mini-Kiro's Today answer (store.day) take, and how
many SQL queries does it run?

    python3 bench.py                 # 150 metrics, a year of entries
    python3 bench.py --metrics 1000

It builds a test database in memory (never your minikiro.db), checks
that day() still gives the same answers as the simple version, then times it.
"""

import argparse
import datetime
import random
import timeit

import db
import store

KINDS = ["count", "number", "boolean"]


def build(metrics, days=365, seed=1):
    """A database with `metrics` metrics and `days` days of random entries."""
    rng = random.Random(seed)
    con = db.connect(":memory:")
    for i in range(metrics):
        con.execute("INSERT INTO metrics (name, kind, position) VALUES (?, ?, ?)",
                    (f"Metric {i:04d}", KINDS[i % 3], i))
    start = datetime.date(2026, 1, 1)
    rows = []
    for d in range(days):
        date = (start + datetime.timedelta(days=d)).isoformat()
        for i in range(metrics):
            kind = KINDS[i % 3]
            for _ in range(rng.randint(0, 3 if kind == "count" else 2)):
                value = rng.randint(0, 1) if kind == "boolean" else round(rng.random() * 10, 1)
                rows.append((f"Metric {i:04d}", date, value))
    con.executemany("INSERT INTO entries (metric, date, value) VALUES (?, ?, ?)", rows)
    con.commit()
    return con, len(rows)


def simple_day(con, date):
    """The obviously right (and slow) answer, to compare with."""
    return [dict(metric, value=store.day_value(con, metric, date)) for metric in store.list_metrics(con)]


def count_queries(con, function, *args):
    """How many SQL statements `function(*args)` runs."""
    statements = []
    con.set_trace_callback(statements.append)
    try:
        function(*args)
    finally:
        con.set_trace_callback(None)
    return len(statements)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("--metrics", type=int, default=150)
    args = parser.parse_args()

    con, entries = build(args.metrics)
    print(f"{args.metrics} metrics, {entries} entries")
    for date in ("2026-06-15", "2026-12-31", "2027-01-01"):
        assert store.day(con, date) == simple_day(con, date), f"day() gives different answers on {date}"
    print("day() gives the same answers as the simple version")

    runs = 50
    best = min(timeit.repeat(lambda: store.day(con, "2026-06-15"), number=runs, repeat=5)) / runs
    print(f"day(): {best * 1000:.2f} ms, {count_queries(con, store.day, con, '2026-06-15')} SQL queries")


if __name__ == "__main__":
    main()
