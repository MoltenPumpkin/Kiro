# Checklist: 096 mini-Kiro Log and Learn

The checks can only see that mini-Kiro behaves the same. These you check
yourself:

- [ ] `db.py` has a `MIGRATIONS` list; migration 1 is the old schema, and
      migration 2 adds the `entries_by_date` index.
- [ ] `db.connect()` runs only the migrations the file hasn't had, and
      `PRAGMA user_version` is `2` afterwards
      (`sqlite3 minikiro.db "PRAGMA user_version"`).
- [ ] Each migration and its `PRAGMA user_version = N` happen in one
      transaction: a migration that fails leaves the database as it was.
- [ ] A database with a higher `user_version` than mini-Kiro knows is
      refused with a clear `RuntimeError`, not opened.
- [ ] `tests/test_db.py` tests all of the above (at least 4 tests).
- [ ] `server.py` has no `print()` or `traceback.print_exc()`: it uses
      `logging.getLogger("minikiro")`, with `log.exception(...)` for a 500.
- [ ] The server logs one line per request, like
      `INFO    minikiro: GET /api/day?date=2026-12-07 200 2ms`.
- [ ] `--log-level warning` hides the request lines; `--log-level debug`
      still works.
- [ ] Running the server against your old `minikiro.db` logs
      `migrating the database to version 1` and `... 2` once, and not
      again the next time.
- [ ] Your test suites from 95 still pass, and `npm run lint` is clean.
