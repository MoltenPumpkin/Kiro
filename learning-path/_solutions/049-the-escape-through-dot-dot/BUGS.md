# Bugs in 049 The Escape Through Dot-Dot

There were **2** bugs.

## Bug 1: the `..` check runs before the path is decoded

- **Where:** `files.py`, `serve()`: `if ".." in path:` checks the raw path,
  but the file is found with `unquote(path)`.
- **What happened:** `/%2e%2e/secret.txt` has no `..` in it, so it passed
  the check; `unquote` then turned it into `/../secret.txt`, which is
  outside `public/`. Anything the server process could read was exposed.
- **Fix:** decode first, `resolve()` the full path, and only serve it if
  `target.is_relative_to(PUBLIC.resolve())`. That's true however the path
  was written, so the `".." in path` check is no longer needed.
- **Cases that show it:** "Encoded dots", "Encoded dots inside a folder",
  "Encoded capital dots".

## Bug 2: content type keys have no dot

- **Where:** `files.py`, `CONTENT_TYPES` has keys `"html"`, `"css"` ...,
  but `target.suffix` is `".html"`, `".css"` ... (with the dot).
- **What happened:** no lookup ever matched, so every file was sent as
  `application/octet-stream`. Browsers ignore a stylesheet sent like that
  and refuse to run a JavaScript module.
- **Fix:** write the keys with dots (`".html"`, `".css"`, `".js"`,
  `".txt"`), as Kiro's `CONTENT_TYPES` does.
- **Cases that show it:** "The home page", "Stylesheet and script", "A
  text file", "A name with a space".
