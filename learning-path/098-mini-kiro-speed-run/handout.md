# 098 · mini-Kiro Speed Run

**Unit 10: Rebuild mini-Kiro, then level it up** · Assignment 98 of 100 · Type: **Refactor** · Time: about 110 minutes

## Mission

mini-Kiro's Today answer asks the database one question per metric: with
150 metrics, that's 151 queries every time you open the app. That pattern
has a name, **N+1 queries**, and it's the classic way apps get slow as they
grow. Replace it with **one grouped query**, split the Vue app so each page
loads only when it's visited, and **measure** both, before and after.
Nothing a user can see may change.

## What you'll learn

- Spotting N+1 queries, and counting queries with `set_trace_callback`.
- One query instead of many: `GROUP BY`, a `WITH` (CTE) and `LEFT JOIN`.
- Measuring with `timeit` (and taking the best of several runs).
- `EXPLAIN QUERY PLAN`: is SQLite using your index?
- Lazy-loaded routes: `component: () => import(...)` and code splitting.

## Why it matters

Kiro avoids N+1 in its own way: `overview()` in `backend/store.py` runs
one query for the metrics and one for every entry, then groups the
values by metric and day in Python. Its Vue app (`web/js/main.js`)
imports every view at the start, which is fine for an app with no build
step. Speed work has one rule above all: **measure first**. Guesses about
what's slow are usually wrong, and a "fix" you didn't measure might do
nothing, or make it worse.

## The concept

**N+1.** One query for the list, then one more per item:

```python
# A shop: the slow way, 1 + N queries.
orders = con.execute("SELECT id FROM orders").fetchall()
totals = {id: con.execute("SELECT SUM(price) FROM items WHERE order_id = ?", (id,)).fetchone()[0]
          for (id,) in orders}

# One query: let the database do the grouping.
totals = dict(con.execute("SELECT order_id, SUM(price) FROM items GROUP BY order_id"))
```

With SQLite in the same process, each query costs only microseconds, so
N+1 hurts less than it does across a network to a database server, where
every query is a round trip. Measure to find out what it costs *here*.

**`WITH`** names a sub-result you can join like a table:

```sql
WITH busy AS (SELECT order_id, COUNT(*) AS n FROM items GROUP BY order_id)
SELECT o.id, busy.n FROM orders AS o LEFT JOIN busy ON busy.order_id = o.id;
```

`LEFT JOIN` keeps every order, even one with no items (its `n` is NULL).
`MAX(id)` within a group finds the newest row, which you can join back to
get its other columns.

**Measuring.** `timeit.repeat(f, number=50, repeat=5)` runs `f` 50 times,
5 rounds; take the `min` (the round least disturbed by everything else
your computer is doing) and divide by 50.

**Lazy routes.** `component: () => import("./pages/InsightsPage.vue")`
tells Vite to put that page in its own file, fetched the first time the
route is visited.

## Your tasks

This is a **Refactor**: the checks pass now, and they must still pass at
the end. Work in `starter/` (mini-Kiro after 97, plus `bench.py`).

1. Run `python3 bench.py` and `python3 bench.py --metrics 1000`. Start a
   `PERF.md` with the times and query counts.
2. Rewrite `store.day(con, date)` as **one** query that gives exactly the
   same answers: a count's value is the sum of that day's entries; a number
   or yes / no is its latest entry (highest `id`); nothing logged is
   `None`; same order as `list_metrics`. Keep `day_value()`: `log()`
   still uses it.
3. Run `bench.py` until it says the answers match and `1 SQL queries`.
   Check the plan:
   `python3 -c "import bench, store; con, _ = bench.build(10); print(con.execute('EXPLAIN QUERY PLAN ' + store.DAY_QUERY, ('2026-06-15',)).fetchall())"`
   (if you keep your query in `DAY_QUERY`).
4. In `src/router.js`, load the Metrics and Insights pages lazily; keep
   Today in the main bundle. Compare `npm run build`'s file list before
   and after.
5. Write the after numbers in `PERF.md` and tick off `tests/CHECKLIST.md`.

## Done when

The 12 cases in `examples/EXAMPLES.md` still pass, your own suites pass,
and the checklist is ticked. Three of the cases:

| Case | Result |
|------|--------|
| Water 1 + 2, Sleep 7 then 7.5, Stretch 1 | `3.0`, `7.5`, `1.0` |
| entries on the 6th and 8th, Today is the 7th | only the 7th's are counted |
| open `/insights` | the lazily loaded page shows 365 days |

```bash
python3 -m unittest discover -s tests -v      # the API cases
cd starter && npm test                        # the page cases
```

For reference, on the computer these were made on: 151 queries and
0.33 ms became 1 query and 0.23 ms at 150 metrics; 1001 queries and
3.1 ms became 1 query and 1.5 ms at 1000. The main bundle went from
121 kB to 112 kB. Your numbers will differ: that's why you measure.

## Stretch goal

Time a whole request rather than just `day()`: run the server and use
`curl -w "%{time_total}\n" -o /dev/null -s "http://localhost:8100/api/day?date=2026-06-15"`
with the 1000-metric database (save `bench.build(1000)` to a file with
`con.backup(sqlite3.connect("big.db"))`). How much of the time is the
query now?

## Reflect

- The speed-up was smaller than "N+1" might make you expect. Why? When
  would it be much bigger?
- What would you have done if `bench.py` had said the answers no longer
  matched?
- Lazy routes make the first page faster and the first visit to the
  others a little slower. Is that a good trade for mini-Kiro?

## Hints

<details><summary>Hint 1</summary>

Group that day's entries per metric once:
`SELECT metric, SUM(value) AS total, MAX(id) AS latest FROM entries WHERE date = ? GROUP BY metric`.
Then `LEFT JOIN` it to `metrics`, and `LEFT JOIN entries` again on
`id = latest` for the latest value.

</details>

<details><summary>Hint 2</summary>

`CASE WHEN m.kind = 'count' THEN d.total ELSE e.value END` picks the
right value for each kind in the `SELECT`.

</details>

<details><summary>Hint 3</summary>

The rows come back as tuples:
`[dict(zip(FIELDS, row[:4]), value=row[4]) for row in con.execute(DAY_QUERY, (date,))]`
turns them into the same dicts as before.

</details>
