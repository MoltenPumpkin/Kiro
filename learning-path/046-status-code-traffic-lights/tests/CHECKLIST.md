# Checklist: 046 Status Code Traffic Lights

- [ ] There's an `AlreadyExists` exception class and a `STATUS_FOR` list.
- [ ] No route function contains `try` or `except`.
- [ ] No route function returns a 4xx or 5xx status: routes only return
      their success (`200` or `201`).
- [ ] `answer()` is the only place that turns an exception into a status.
- [ ] A 500 sends `{"error": "server error"}` and prints the traceback.
- [ ] Every error message is exactly what it was before.
- [ ] The checks passed after each route you changed.
