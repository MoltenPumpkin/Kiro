# 049 · The Escape Through Dot-Dot

**Unit 5: The web backend** · Assignment 49 of 100 · Type: **Debug** (2 bugs) · Time: about 55 minutes

## Mission

The museum's file server shows visitors the files in its `public/`
folder. Next to that folder sits `secret.txt`, which nobody should ever
see. The server even checks for `..` in the path. And yet a visitor asked
for `/%2e%2e/secret.txt` and walked out with the secret. Meanwhile,
browsers refuse to run the museum's JavaScript and won't style its pages.
Find the **2** bugs.

## What you'll learn

- **Path traversal**: escaping a folder with `..`.
- Why you check a path **after** decoding it, and how `resolve()` and
  `is_relative_to()` make the check reliable.
- **Content types** for files, and why browsers care.

## Why it matters

Kiro's `serve_file()` in `backend/api.py` sends the files in `web/` and
must never send `my_data.db`, which sits right next to that folder. It
decodes the path, `resolve()`s it, and refuses anything that isn't
`is_relative_to(WEB_DIR)`. Then it looks up the right `Content-Type` in
`CONTENT_TYPES` so your browser runs Kiro's JavaScript modules.

## The concept

`..` means "the folder above". A path like `public/../secret.txt` leaves
`public/`. That's **path traversal**, and it's a classic hole.

Checking the text for `".." in path` isn't enough, because URLs are
**percent-encoded**: `%2e` is a `.`, so `/%2e%2e/secret.txt` contains no
`..` until it's decoded with `unquote()`. Always decode first, then check
the **real** location:

```python
from pathlib import Path
from urllib.parse import unquote

ROOT = Path("gallery").resolve()
target = (ROOT / unquote("/%2e%2e/notes.txt").lstrip("/")).resolve()
target                         # .../notes.txt  (outside the gallery!)
target.is_relative_to(ROOT)    # False -> refuse
```

`resolve()` turns a path into its real, absolute form, with every `..`
worked out. `is_relative_to(ROOT)` then asks "is it inside ROOT?".

**Content types.** The browser decides what to do with a file from the
`Content-Type` header, not from its name. A stylesheet sent as
`application/octet-stream` ("some bytes") is ignored, and a JavaScript
module must come as `text/javascript`. `Path("app.js").suffix` is
`".js"`, with the dot.

## Your tasks

1. Run the checks and read the failing cases.
2. Fix `serve()` in `starter/files.py` so no request can reach a file
   outside `public/`, however it's written. Use `resolve()` and
   `is_relative_to()`; the `".."` check can go.
3. Find why every file is sent as `application/octet-stream`, and fix it.

## Done when

All 12 cases in `examples/EXAMPLES.md` pass. Three of them:

| Request | Answer |
|---------|--------|
| `GET /app.js` | `200 text/javascript` |
| `GET /%2e%2e/secret.txt` | `404`, `Not found` |
| `GET /notes/my%20list.txt` | `200`, the file `public/notes/my list.txt` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Serve `public/index.html` for a folder (`GET /notes/` → `public/notes/index.html`
if it exists).

## Reflect

- Why is a check on the *decoded, resolved* path stronger than any check
  on the text of the request?
- Why answer `404` (not `403`) for a file outside the folder?

## Hints

<details><summary>Hint 1</summary>

The `..` check runs on `path`, but the file is found with `unquote(path)`.
Which one does the attacker control?

</details>

<details><summary>Hint 2</summary>

```python
target = (PUBLIC / unquote(path).lstrip("/")).resolve()
if not target.is_relative_to(PUBLIC.resolve()) or not target.is_file():
    return self.send(404, b"Not found", TEXT)
```

</details>

<details><summary>Hint 3</summary>

Print `target.suffix` and the keys of `CONTENT_TYPES`. Spot the difference.

</details>
