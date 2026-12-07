# 039 · Index Card Speedrun

**Unit 4: Storing data with SQLite** · Assignment 39 of 100 · Type: **Extend** · Time: about 50 minutes

## Mission

The Activity Log has 100,000 events, and finding one day's runs takes
forever: SQLite reads every single row to find them. Worse, importing the
same file twice stores every activity twice. Add two **indexes**: one to
make the search fast, and one that makes duplicate imports impossible.

## What you'll learn

- **Indexes**: what they are and when they help.
- `EXPLAIN QUERY PLAN`: asking SQLite *how* it will run a query.
- **Unique** and **partial** indexes (`WHERE ... IS NOT NULL`).
- `with con:` for a one-statement transaction.

## Why it matters

Open `backend/db.py` and find `INDEXES`. The first, `metrics_by_day`, keeps
the Today and Charts pages fast however many years of data you have. The
second, `metrics_by_source`, is a **partial unique index** on `(source,
external_id)`: it's why importing the same Strava activities twice never
creates duplicates, while hand-typed entries (which have no external id)
are never blocked.

## The concept

Without help, `SELECT ... WHERE kind = 'run' AND day = '2026-12-07'` makes
SQLite read every row and check it: a **scan**. An **index** is a sorted
list of some columns, with a pointer to each row, like the index at the back
of a book. With one, SQLite jumps straight to the right rows: a **search**.

```sql
CREATE INDEX IF NOT EXISTS songs_by_artist ON songs (artist, year);
```

An index on `(artist, year)` helps queries that filter by `artist`, or by
`artist` and `year`, but not by `year` alone (like a phone book sorted by
surname can't find first names). Indexes cost a little space and make writes
slightly slower, so add them for the queries you actually run.

`EXPLAIN QUERY PLAN` shows SQLite's plan instead of running the query:

```python
for row in con.execute("EXPLAIN QUERY PLAN SELECT * FROM songs WHERE artist = ?", ("Abba",)):
    print(row[3])
# before:  SCAN songs
# after:   SEARCH songs USING INDEX songs_by_artist (artist=?)
```

If every column the query needs is in the index, it says `USING COVERING
INDEX` (even better: the table isn't touched at all).

A **unique index** refuses duplicate values, like `UNIQUE` in assignment 35.
A **partial** index only covers some rows:

```sql
CREATE UNIQUE INDEX IF NOT EXISTS one_per_ticket
ON bookings (event, ticket_no) WHERE ticket_no IS NOT NULL;
```

Rows with no ticket number aren't in the index, so they never clash.

`with con:` runs its block as a transaction: commit on success, roll back
on an error (the same rule you fixed by hand in assignment 36).

## Your tasks

`starter/events.py` stores events and can show a query's plan with
`plan()`. Add:

1. `uses_index(con, sql, params=())`: `True` if any line of the query's plan
   contains `USING INDEX` or `USING COVERING INDEX`.
2. `add_indexes(con)`: an index `events_by_kind_day` on `(kind, day)`, and a
   partial unique index `events_by_source` on `(source, external_id)` for
   rows where `external_id` isn't NULL. Safe to run twice.
3. `import_event(con, source, external_id, kind, day, value)`: add the
   event and return `True`, or return `False` if it's already there (the
   index raises `sqlite3.IntegrityError`).

Then run `python3 events.py` to time the search before and after.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Results |
|-------|---------|
| uses_index(the day search), add_indexes, uses_index again | `False`, `None`, `True` |
| add_indexes, import strava 123 twice | `True`, `False` |
| add_indexes, a manual event (no id) twice | `True`, `True` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Find a query from earlier in this unit that would benefit from an index,
add one, and prove it with `uses_index`.

## Reflect

- Why not put an index on every column?
- Creating the unique index fails on a table that already has duplicates
  (see the last case). How would you clean the table up first?

## Hints

<details><summary>Hint 1</summary>

`uses_index`: loop over `plan(con, sql, params)` and check each line with
`"USING INDEX" in line or "USING COVERING INDEX" in line`.

</details>

<details><summary>Hint 2</summary>

The partial unique index: `CREATE UNIQUE INDEX IF NOT EXISTS events_by_source
ON events (source, external_id) WHERE external_id IS NOT NULL`. Commit after.

</details>

<details><summary>Hint 3</summary>

`import_event`: `try:` then `with con: con.execute("INSERT ...", (...))`,
then `except sqlite3.IntegrityError: return False`, and `return True` at the
end.

</details>
