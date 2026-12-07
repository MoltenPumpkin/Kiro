# Bugs in 018 The JSON Jar of Secrets

There was **1** bug.

## Bug 1: scores are saved as Python text, not JSON

- **Where:** `jar.py`, `save_scores`, the line
  `path.write_text(str(scores) + "\n", ...)`.
- **What happened:** `str(scores)` writes Python's way of showing a
  dictionary, `{'ana': 50}`, with single quotes. That isn't JSON, so the next
  `load_scores` (on `reload`, or the next time the program starts) raised
  `JSONDecodeError`, printed "damaged" and started with an empty jar.
- **Fix:** `path.write_text(json.dumps(scores, indent=2, sort_keys=True) + "\n",
  encoding="utf-8")`, which also gives the indent and order the docstring
  promises.
- **Cases that show it:** every case that adds a score (the file contents
  differ), and most clearly "Add, then reload".
