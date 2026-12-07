# Checklist: 050 Boss: The Kiro API

The cases check everything a request can show. Check these yourself:

- [ ] `tests/test_my_api.py` has three cases of your own, and they pass.
- [ ] No route function contains SQL: every query is in `storage.py`.
- [ ] No route function picks an error status; they raise, and `answer()`
      maps exceptions to statuses in one place.
- [ ] Each request's connection is closed in a `finally:` block.
- [ ] A bug in a route (try adding `1 / 0` to one for a moment) gives
      `500 {"error": "server error"}` and prints a traceback.
- [ ] `main()` binds to `127.0.0.1`.
