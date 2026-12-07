# 050 · Boss: The Kiro API

**Unit 5: The web backend** · Assignment 50 of 100 · Type: **Build** (boss level) · Time: about 100 minutes

## Mission

Boss level! Put a web API on top of your storage engine from assignment 40,
so mini-Kiro can be used from a browser. Metrics, entries, quick logging
and a day's value, all as JSON, with real routing, input checks, the
right status for every problem, and all three locks.

## What you'll learn

Nothing brand new. You'll combine everything in this unit:

- serving JSON with `http.server` (41, 42);
- query strings (43) and a regex router (44);
- request bodies (45) and one place for error statuses (46);
- input cleaning (47) and the three locks (48);
- the storage layer (40), now with a database file per server.

## Why it matters

This is a small `backend/api.py`. When you're done, open Kiro's and
compare: `ROUTES` and `@route`, `Request.json()`, the `clean_*` functions,
`handle_any()` with its two security checks, and `run()` mapping exceptions
to statuses. You'll recognise every piece.

## The concept

**Thin routes.** Each route does three things: read and clean its input,
call **one** storage function, and shape the answer. No SQL, no status
juggling:

```python
@route("GET", "/api/playlists")
def get_playlists(request):
    rows = library.list_playlists(request.con)                 # storage does the work
    return 200, [{"name": name, "songs": songs} for name, songs in rows]
```

**One connection per request.** `sqlite3` connections shouldn't be shared
between the server's threads, so open one for each request, run `set_up`
on it, and always close it in a `finally:` block.

**Layers of checks.** The handler checks *who's asking* (locks), the route
checks *what was sent* (cleaning), and storage checks *what makes sense*
(unknown metric, duplicate). Each layer raises; `answer()` turns it into
a status.

## Your tasks

`starter/storage.py` is a finished storage layer (assignment 40's
solution). Write `starter/api.py` so that:

| Request | Body or query | Answer |
|---------|---------------|--------|
| `GET /api/metrics` | | `200` `[{"name", "kind", "aggregate"}, ...]` |
| `POST /api/metrics` | `{"name", "kind"?, "aggregate"?}` | `201` the new metric, as above |
| `GET /api/entries` | `?metric= &start= &end= &page= &per_page=` (all optional) | `200` `[{"id", "metric", "date", "time", "value"}, ...]` |
| `POST /api/entries` | `{"metric", "date", "value", "time"?}` | `201` `{"id": n}` |
| `DELETE /api/entries/<id>` | | `200` `{"deleted": id}` |
| `POST /api/log` | `{"metric", "date", "mode", "value", "time"?}` | `200` `{"value", "entries"}` |
| `GET /api/day` | `?metric= &date=` | `200` `{"value", "entries"}` |

And:

1. **Locks:** `Host` must be localhost (403
   `{"error": "this server only answers on localhost"}`); every method but
   GET needs `X-Kiro: 1` (403 `{"error": "missing X-Kiro header"}`).
2. **Cleaning:** dates are real `YYYY-MM-DD` dates; a time is `""` or
   `HH:MM`; a metric name is text; a value is a number (not `true`), and
   may be `null` only for `/api/log`; `page` and `per_page` are whole
   numbers.
3. **Statuses:** `ValueError` → 400, `LookupError` → 404 (an unknown entry
   is `{"error": "no entry <id>"}`), anything else → 500
   `{"error": "server error"}`; an unknown path → 404, a known path with the
   wrong method → 405. Every error body is `{"error": "..."}`.
4. **Storage:** each request opens `DB_FILE`, runs `storage.set_up`, and
   closes the connection afterwards.
5. **Your own tests:** add three cases of your own to a new file,
   `tests/test_my_api.py`, using `run_case` with an `http` case (look at
   `examples/cases.json` for the shape).

## Done when

All 13 cases in `examples/EXAMPLES.md` pass, and your own tests pass. Three
of them:

| Request | Answer |
|---------|--------|
| `POST /api/log` `{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}` | `200`, `{"value": 1.0, "entries": 1}` |
| `POST /api/entries` with date `2026-02-30` | `400` |
| `GET /api/day?metric=Nope&date=2026-12-07` | `404` |

```bash
python3 -m unittest discover -s tests -v
```

Then run `python3 api.py` and try it with `curl`:

```bash
curl -X POST -H 'X-Kiro: 1' -d '{"name": "Water"}' http://localhost:8050/api/metrics
```

## Stretch goal

Add `GET /api/export.json`: every metric with all its entries, as one
download (look at Kiro's `export_json`).

## Reflect

- Which layer (handler, route, storage) caught each kind of bad input?
- What would you need to change to swap SQLite for a different database?

## Hints

<details><summary>Hint 1</summary>

Start with the skeleton from assignment 46: `route()`, `read_json()`,
`answer()` with `STATUS_FOR`. Put the locks at the top of `answer()`, as in
48. Make a small `Request` object (or just pass `con`, `query` and the
handler) to each route.

</details>

<details><summary>Hint 2</summary>

Cleaning helpers: `clean_date(raw, field)` (pattern, then
`datetime.date.fromisoformat`, as in 47); `clean_time(raw)` with
`re.fullmatch(r"(\d{2}:\d{2})?", raw)`; `clean_value(raw, allow_none)`;
`whole_number(query, name, default)`.

</details>

<details><summary>Hint 3</summary>

In `answer()`, after finding the route:

```python
con = sqlite3.connect(DB_FILE)
try:
    storage.set_up(con)
    status, data = function(Request(self, con, query), **params)
except Exception as error:
    ...   # STATUS_FOR, as in 46
finally:
    con.close()
```

</details>
