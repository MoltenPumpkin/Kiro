# 091 · mini-Kiro Foundations

**Unit 10: Rebuild mini-Kiro, then level it up** · Assignment 91 of 100 · Type: **Build** · Time: about 120 minutes

## Mission

The last unit! You'll rebuild Kiro, smaller and cleaner, from pieces
you've already made: a Python API on SQLite, and a Vue app built with
Vite. Then you'll give it what the real Kiro lacks: tests, logging,
security, speed and backups. Today you lay the foundations: the
database, the API, and a Vue app that shows today's numbers, running
together in development and in production.

Every assignment in this unit starts from the finished mini-Kiro of the
one before, so you always have a working app to build on.

## What you'll learn

- How the parts of a full-stack app fit together, and where each file goes.
- Running two servers in development (Vite and Python, with a proxy), and
  one in production (Python serving the built `dist/`).
- Splitting the back end into `db.py` (tables), `store.py` (rules) and
  `server.py` (HTTP), and the front end into router, store and pages.

## Why it matters

Kiro grew one file at a time: `backend/api.py` alone mixes routes, rules
and SQL, and its Vue app has no build step, no tests and no types of
store. mini-Kiro starts with a shape that can grow: each layer only talks
to the one below it, so you can test it, replace it or speed it up
without touching the others. Compare `backend/db.py` and `backend/store.py`
with yours as you go.

## The concept

**The layers.**

```text
 Browser                         Python (server.py, port 8100)
 ───────                         ──────
 pages/TodayPage.vue             route: GET /api/day?date=...
   │ uses                          │ calls
 stores/day.js (Pinia)  ──fetch──► store.day(con, date)      (rules: store.py)
   │ calls                         │ runs SQL on
 api.js                          db.connect(path)            (tables: db.py)
```

- `db.py` knows the tables. Nothing else writes `CREATE TABLE`.
- `store.py` knows the rules ("a count adds up, a number keeps the
  latest"). Its functions take an open connection and raise `ValueError`
  or `LookupError`; they know nothing about HTTP.
- `server.py` turns requests into store calls and errors into status
  codes (400, 404), and serves the built app.
- On the Vue side, a page asks a Pinia store, the store calls `api()`, and
  `api()` is the only thing that knows about `fetch`.

**Development and production.**

```text
development:  npm run dev  (5173, the page)  ──/api/...──►  python3 server.py  (8100)
production:   npm run build  →  dist/        python3 server.py serves dist/ AND /api/
```

In production, an address like `/metrics` has no file in `dist/`, so the
server answers it with `index.html` and the router shows the right page
(you met this in 70).

**The tables.**

```sql
CREATE TABLE IF NOT EXISTS metrics (
    name TEXT PRIMARY KEY,
    kind TEXT NOT NULL DEFAULT 'count' CHECK (kind IN ('count', 'number', 'boolean')),
    color TEXT NOT NULL DEFAULT '#338ced',
    position INTEGER NOT NULL DEFAULT 0
);
```

`entries` has an `id` (integer primary key), a `metric` that
`REFERENCES metrics (name) ON UPDATE CASCADE ON DELETE CASCADE`, a `date`
and a `value` (`REAL`), plus an index on `(metric, date)`, because every
question mini-Kiro asks is "this metric, on these days".

## Your tasks

Given in `starter/`: the Vite project (`package.json` with Pinia and Vue
Router, `vite.config.js` with the proxy, `index.html`, `src/main.js`,
`src/api.js`, `src/dates.js`, `src/styles.css`), `db.py`'s `connect()`,
the checks at the top of `store.py` (`clean_name` ... `get_metric`), and
`server.py`'s routing, error handling and file serving. You write:

1. **`db.py`**: `SCHEMA`, the two tables and the index above.
2. **`store.py`**:
   - `list_metrics(con)`: dicts with `name`, `kind`, `color`, `position`,
     ordered by position then name.
   - `create_metric(con, name, kind="count", color="#338ced")`: check
     each field (the `clean_` functions), refuse a name that exists in any
     capitals (`ValueError("there's already a metric called NAME")`), put
     it at the end (`MAX(position) + 1`), and return it.
   - `day_value(con, metric, date)`: a count's `SUM`; for other kinds the
     latest entry's value; `None` if there's nothing.
   - `day(con, date)`: every metric with an extra `value` for that date.
   - `log(con, name, date, mode, value)`: `"add"` inserts an entry (counts
     only); `"set"` deletes the day's entries and inserts one (`None`
     clears the day; a boolean takes only 1 or 0). Returns
     `{"metric", "date", "value"}` with the day's new value.
3. **`server.py`**: `GET /api/metrics`, `POST /api/metrics` (`201`),
   `GET /api/day?date=...`, `POST /api/log` (body `{metric, date, mode, value}`).
4. **The app**:
   - `src/router.js`: `/` shows `TodayPage`, anything else redirects to `/`.
   - `src/stores/day.js`: `useDayStore` with `date`, `metrics`, `loaded`,
     `error`, and `load(date)` (`GET /api/day?date=...`).
   - `src/App.vue`: a header with `<h1>mini-Kiro</h1>` and a
     `<nav aria-label="Pages">` holding a `RouterLink` to Today, then the
     page.
   - `src/pages/TodayPage.vue`: `.date-title` (`niceDate` of today), then
     an `li.metric-row` per metric with `.metric-name` and `.metric-value`
     (counts show `0` for nothing, yes/no metrics `Yes`/`No`, numbers
     `–`); `.message` "No metrics yet." or `.error`.
5. Run it both ways: `python3 server.py` with `npm run dev`, then
   `npm run build` and `python3 server.py` alone. Add a metric with curl
   (`curl -X POST -H 'X-Kiro: 1' -d '{"name": "Water"}' localhost:8100/api/metrics`)
   and watch it appear.

## Done when

All 15 cases in `examples/EXAMPLES.md` pass. Three of them:

| Case | Result |
|------|--------|
| log 1 then 2 glasses of Water on 7 December | `/api/day` says `3.0` |
| create `water` when `Water` exists | `400`, `there's already a metric called water` |
| open `/settings/nope` | redirected to `/`, today's page |

```bash
python3 -m unittest discover -s tests -v      # the API cases
cd starter && npm test                        # the page cases
```

## Stretch goal

Add `GET /api/health`, answering `{"ok": true, "metrics": N}`, and show a
small "server offline" banner in the app when it fails.

## Reflect

- Which file would you change to add a new kind of metric? To change the
  colour of the header? To log from a phone shortcut?
- Why does `store.py` raise `ValueError` instead of returning `400`?

## Hints

<details><summary>Hint 1</summary>

Every route is two lines: read what it needs (`request.query.get("date")`,
`request.json()`), call one `store` function, return `status, data`.

</details>

<details><summary>Hint 2</summary>

`SELECT COALESCE(MAX(position) + 1, 0) FROM metrics` gives the next
position, or 0 when the table is empty. For "in any capitals", add
`COLLATE NOCASE` to the comparison.

</details>

<details><summary>Hint 3</summary>

In `TodayPage.vue`, `onMounted(() => store.load(localDay()))`, and take
the store's fields with `storeToRefs(store)` (assignment 68).

</details>
