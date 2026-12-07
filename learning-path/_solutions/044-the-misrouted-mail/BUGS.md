# Bugs in 044 The Misrouted Mail

There were **2** bugs.

## Bug 1: route patterns have no `$` at the end

- **Where:** `router.py`, `route()`: `re.compile("^" + pattern)`.
- **What happened:** `pattern.match(path)` only checks that the pattern fits
  the *start* of the path. `^/api/entries` fits `/api/entries/7`,
  `/api/entries/latest` and even `/api/entriesXYZ`, and the list route is
  registered first, so it won every time.
- **Fix:** `re.compile(f"^{pattern}$")`, so the pattern must match the
  whole path (as in Kiro's `route()`).
- **Cases that show it:** "One entry", "The latest entry", "Look-alike
  paths", "Delete an entry".

## Bug 2: ids from the path are compared as strings

- **Where:** `router.py`, `get_entry()` and `delete_entry()`:
  `entry["id"] == entry_id`.
- **What happened:** named groups always capture text, so `entry_id` is
  `"2"`, and `2 == "2"` is `False` in Python. Every lookup said "no entry".
- **Fix:** `number = int(entry_id)` and compare with `number` (the `\d+`
  pattern guarantees it's all digits). Both functions need it.
- **Cases that show it:** "One entry", "Delete an entry".
