# 040 · Boss: The Storage Engine

**Unit 4: Storing data with SQLite** · Assignment 40 of 100 · Type: **Build** (boss level) · Time: about 90 minutes

## Mission

Boss level! Build the storage engine for mini-Kiro: the layer every later
unit stands on. Metrics, entries, quick logging with "add" and "set", a day's
value using each metric's own way of adding up, paging through entries, and
upgrading older databases. Everything from this unit in one file.

## What you'll learn

Nothing brand new, and that's the point. You'll combine:

- tables, constraints and an index (31, 35, 39);
- safe, parameterized queries with optional filters and paging (32, 33);
- upserts (35) inside transactions (36);
- an idempotent upgrade (37).

## Why it matters

You're building a small version of Kiro's own `backend/db.py` and
`backend/store.py`. Compare when you're done: your `log()` is Kiro's
`log()`, your `entries()` is its `list_entries()`, and your `set_up()` is its
`set_up()`. In unit 5 an HTTP API will sit on top of this file.

## The concept

**Layers.** A **storage layer** is the only code that talks SQL. Everything
else (a web server, a command line) calls its functions and never sees a
query. That keeps the SQL in one place you can test on its own, like these
checks do.

A worked example of one layer function with every safety net from this unit
(a different table, so not the solution):

```python
def rename_playlist(con, old, new):
    new = new.strip()
    if not new:
        raise ValueError("a playlist needs a name")          # check first
    try:
        with con:                                            # all or nothing
            cur = con.execute("UPDATE playlists SET name = ? WHERE name = ?", (new, old))
            if cur.rowcount != 1:
                raise LookupError(f"no playlist called {old!r}")
    except sqlite3.IntegrityError:                           # UNIQUE said no
        raise ValueError(f"{new!r} already exists") from None
    return new
```

Turning a database error into a `ValueError` or `LookupError` means callers
don't need to know about SQLite. Unit 5's API will turn those into HTTP
errors.

## Your tasks

Write `starter/storage.py`. The docstrings there are the full spec;
here's the summary:

| Function | Does |
|----------|------|
| `set_up(con)` | create `metrics` and `entries` (and the index), and add `metrics.aggregate` to old databases. Safe to run again. |
| `create_metric(con, name, kind="count", aggregate="sum")` | validate, add, return the name |
| `list_metrics(con)` | `[[name, kind, aggregate], ...]` A-Z |
| `add_entry(con, metric, day, value, time="")` | one entry; return its id |
| `log(con, metric, day, mode, value, time="")` | `"add"` or `"set"` in one upsert; return `day_value` |
| `day_value(con, metric, day)` | `{"value": ..., "entries": n}` using the metric's aggregate |
| `entries(con, metric=None, start=None, end=None, page=1, per_page=10)` | newest first, filtered, paged |
| `delete_entry(con, entry_id)` | `True` if it existed |

Errors: an unknown metric is `LookupError`; anything else invalid
(a bad kind, aggregate, mode or page; a duplicate) is `ValueError`.

## Done when

All 13 cases in `examples/EXAMPLES.md` pass. Values are stored as `REAL`,
so they come back as `1.0` rather than `1`. Three of them:

| Steps | Results |
|-------|---------|
| create Water; log add 1, add 1, add 2 | `{'value': 1.0, 'entries': 1}`, then `2.0`, then `4.0` |
| log add 1, then add -1 | the entry is deleted: `{'value': None, 'entries': 0}` |
| an old database with Water and Weight | `set_up` gives both the `'sum'` aggregate |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add `rename_metric(con, old, new)` that renames the metric *and* moves its
entries, in one transaction.

## Reflect

- Which of this unit's assignments did you look back at most?
- Your `log()` does a read, an upsert and maybe a delete. Why must they be
  one transaction?

## Hints

<details><summary>Hint 1</summary>

Copy the `TABLES` / `NEW_COLUMNS` / `INDEXES` pattern from assignment 37 (and
from Kiro's `backend/db.py`). Write a `get_metric(con, name)` helper that
returns `(kind, aggregate)` or raises `LookupError`; most functions start by
calling it.

</details>

<details><summary>Hint 2</summary>

`log` "add": `INSERT INTO entries (metric, date, time, value) VALUES (?, ?,
?, ?) ON CONFLICT (metric, date, time) DO UPDATE SET value = COALESCE(value,
0) + excluded.value`, then `DELETE ... WHERE ... AND value <= 0`. "set" with
`None` is a `DELETE`; otherwise `... DO UPDATE SET value = excluded.value`.

</details>

<details><summary>Hint 3</summary>

`day_value`: fetch the values `ORDER BY time, id`; with none, return
`{"value": None, "entries": 0}`. Then `sum`, `max`, `min`,
`round(sum(values) / len(values), 2)` for `avg`, and `values[-1]` for `last`.
`entries`: reuse assignment 33's filters, with `ORDER BY date DESC, time
DESC, id DESC`.

</details>
