# 096 · mini-Kiro Log and Learn

**Unit 10: Rebuild mini-Kiro, then level it up** · Assignment 96 of 100 · Type: **Refactor** · Time: about 100 minutes

## Mission

Two things in mini-Kiro won't survive growing up. The schema is one big
`CREATE TABLE IF NOT EXISTS` script, so the day you need a new column,
existing databases never get it. And the server talks with `print()` or
not at all, so when something goes wrong at 2 a.m. there's nothing to
read. Give mini-Kiro **numbered migrations** tracked by
`PRAGMA user_version`, and **real logging**, without changing anything it
does.

## What you'll learn

- Schema migrations: a numbered list of changes, each run exactly once.
- `PRAGMA user_version`: a number SQLite stores in the file, for you.
- Running a migration all-or-nothing in a transaction.
- Python's `logging`: loggers, levels, `basicConfig`, `log.exception`.

## Why it matters

Kiro has the problem this assignment solves. `backend/db.py` upgrades an
old `my_data.db` by looking at which columns each table has
(`column_names()`, `PRAGMA table_info`) and adding the missing ones
(`NEW_COLUMNS`). That works for adding a column, but can't rename one,
move data or remember what it has already done. Numbered migrations and
`PRAGMA user_version` can. Kiro also reports requests with `print()` in
`backend/api.py`; `logging` lets you choose how much you see.

## The concept

**Migrations.** Never edit the schema in place: *add a step*.

```python
# A different app: a recipe box.
MIGRATIONS = [
    "CREATE TABLE recipes (id INTEGER PRIMARY KEY, title TEXT NOT NULL);",     # 1
    "ALTER TABLE recipes ADD COLUMN minutes INTEGER;",                          # 2
]

def migrate(con):
    current = con.execute("PRAGMA user_version").fetchone()[0]     # 0 for a new file
    for number, sql in enumerate(MIGRATIONS, start=1):
        if number > current:
            con.executescript(f"BEGIN; {sql} PRAGMA user_version = {number}; COMMIT;")
```

Putting `PRAGMA user_version = N` *inside* the same transaction means
the migration and the note that it happened land together, or not at
all. (`executescript` commits anything pending first, then runs your
`BEGIN ... COMMIT`; if a line fails, call `con.rollback()`.)

**Logging** instead of `print`:

```python
import logging
log = logging.getLogger("recipes")            # one logger per program (or module)

log.info("saved %s", title)                   # routine news
log.warning("no picture for %s", title)       # something odd
try:
    ...
except Exception:
    log.exception("saving %s failed", title)  # ERROR, with the traceback

# once, at start-up, in main():
logging.basicConfig(level="INFO", format="%(asctime)s %(levelname)-7s %(name)s: %(message)s")
```

Pass values as arguments (`"saved %s", title`), not with an f-string:
the text is only built if the line is actually shown. A library module
(`db.py`) only gets a logger; only `main()` decides where lines go.

## Your tasks

This is a **Refactor**: the checks pass now, and they must still pass at
the end. Work in `starter/` (mini-Kiro after 95).

1. **`db.py`**: replace `SCHEMA` and `set_up()` with a `MIGRATIONS` list:
   1 is today's schema (keep `IF NOT EXISTS`, so a database made before
   migrations goes through it unharmed), 2 adds
   `CREATE INDEX IF NOT EXISTS entries_by_date ON entries (date)`.
   Write `version(con)` and `migrate(con)`, and have `connect()` call
   `migrate()`. Each migration runs in its own transaction; a database
   newer than mini-Kiro knows raises
   `RuntimeError("this database is from a newer mini-Kiro ...")`.
   Log each migration with `logging.getLogger("minikiro.db")`.
2. **`tests/test_db.py`**: a new database gets every migration; running
   `migrate` again changes nothing; an old database (made with the old
   SQL, no `user_version`) keeps its rows; a newer one is refused; a
   failing migration changes nothing (`unittest.mock.patch.object(db,
   "MIGRATIONS", [...])` can add a broken one).
3. **`server.py`**: `log = logging.getLogger("minikiro")`.
   - `traceback.print_exc()` becomes `log.exception(...)`.
   - One `INFO` line per request: method, path, status and time
     (override `handle_one_request` and `send_response`).
   - `main()` gets `--log-level` (default `info`), calls
     `logging.basicConfig(...)`, migrates the database before serving,
     and logs the start-up line instead of printing it.
4. Tick off `tests/CHECKLIST.md`, and run your suites from 95 again.

## Done when

The 10 cases in `examples/EXAMPLES.md` still pass, your own tests pass,
and the checklist is ticked. Three of the cases:

| Case | Result |
|------|--------|
| open a database from before migrations | Water `2.0` and Sleep `7.5` are still there |
| change it: add 1 to Water, rename Sleep | Water `3.0`, Rest `7.5` |
| `POST /api/metrics` with `X-Kiro: 0` | `403`, and no metric is made |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Write migration 3 for real: add a `note TEXT` column to `entries`
(`ALTER TABLE entries ADD COLUMN note TEXT`), run mini-Kiro on your old
database, and check with `sqlite3 minikiro.db ".schema entries"`. Then
think about what migration 4 would need to *remove* a column.

## Reflect

- Why must you never edit migration 1 once someone has run it?
- What would happen if `PRAGMA user_version = N` ran in a separate
  transaction after the migration, and the power went off in between?
- Which of your log lines would you want to read after a crash?

## Hints

<details><summary>Hint 1</summary>

`enumerate(MIGRATIONS, start=1)` gives each migration its number. Skip
those with `number <= version(con)`.

</details>

<details><summary>Hint 2</summary>

`BaseHTTPRequestHandler.handle_one_request()` reads and answers one
request. Time it, and record the status in your own `send_response(self,
code, message=None)` before calling `super().send_response(...)`. Set
`self.command = None` first: on a kept-alive connection the last
request's command is still there when the connection closes.

</details>

<details><summary>Hint 3</summary>

The tests and the checks never call `logging.basicConfig()`, so they
stay quiet: without it, Python only shows `WARNING` and worse.

</details>
