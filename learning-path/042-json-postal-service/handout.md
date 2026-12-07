# 042 · JSON Postal Service

**Unit 5: The web backend** · Assignment 42 of 100 · Type: **Extend** · Time: about 50 minutes

## Mission

The Post Office's stamp museum has an **API**: other programs can ask it
for its stamps, in JSON. Right now it only knows two questions. Teach it
four more: how many stamps, what they're worth in total, one stamp by its
number, and which countries are in the collection.

## What you'll learn

- What an **API** is, and why APIs answer in **JSON**.
- `Content-Type: application/json`.
- Choosing the right **status code**, and sending errors as JSON too.
- Reading a number out of a path (`/api/stamps/3`).

## Why it matters

Kiro's page in your browser never touches the database. It asks the server
for JSON: `GET /api/trackers`, `GET /api/entries`. `Handler.run()` in
`backend/api.py` turns whatever a route returns into JSON with
`json.dumps(result)` and sends it as `application/json`. That's the
`send_json` you'll use here.

## The concept

An **API** (Application Programming Interface) is a set of questions one
program can ask another. A **web API** answers HTTP requests, usually in
**JSON**, because every language can read it:

```python
def send_json(self, status, data):
    body = json.dumps(data).encode("utf-8")
    self.send_response(status)
    self.send_header("Content-Type", "application/json")
    self.send_header("Content-Length", str(len(body)))
    self.end_headers()
    self.wfile.write(body)
```

`application/json` tells the client "this body is JSON, decode it".

**Errors are answers too.** A missing thing gets status `404` *and* a JSON
body saying what went wrong, so the program asking can show a useful
message:

```python
self.send_json(404, {"error": "no planet 9"})
```

**A number in the path.** `/api/planets/3` asks for planet 3. Check the
start of the path, then that the rest is all digits:

```python
prefix = "/api/planets/"
if path.startswith(prefix) and path[len(prefix):].isdigit():
    number = int(path[len(prefix):])
```

`"3".isdigit()` is `True`; `"abc"`, `""` and `"-1"` are not, so those never
reach `int()`.

## Your tasks

`starter/postal.py` answers `GET /api/stamps` (all six) and
`GET /api/stamps/oldest`. Add, keeping those working:

1. `GET /api/stamps/count` → `{"count": 6}`.
2. `GET /api/stamps/total` → `{"pence": ...}`, the stamps' total value.
3. `GET /api/stamps/<id>` → that stamp, or `404` with
   `{"error": "no stamp <id>"}`.
4. `GET /api/countries` → the countries in the collection, A–Z, each once.
5. Any other path → `404` with `{"error": "nothing at <path>"}`.

As before, ignore any `?...` at the end of the path.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Request | Answer |
|---------|--------|
| `GET /api/stamps/count` | `200`, `{"count": 6}` |
| `GET /api/stamps/9` | `404`, `{"error": "no stamp 9"}` |
| `GET /api/stamps/abc` | `404`, `{"error": "nothing at /api/stamps/abc"}` |

```bash
python3 -m unittest discover -s tests -v
```

Try them in your browser too: `python3 postal.py`, then open
`http://localhost:8042/api/stamps/count`.

## Stretch goal

Add `GET /api/stamps/by-country`: `{"UK": 2, "France": 1, ...}`.

## Reflect

- Why send `{"error": ...}` as JSON instead of a plain text message?
- `/api/stamps/count` and `/api/stamps/<id>` both start with
  `/api/stamps/`. Why doesn't "count" get treated as an id?

## Hints

<details><summary>Hint 1</summary>

`count` and `total` are one line each: `len(STAMPS)`, and `sum(...)` over
the stamps' `"pence"`.

</details>

<details><summary>Hint 2</summary>

For one stamp, loop over `STAMPS` and send the one whose `"id"` equals the
number; after the loop, send the 404.

</details>

<details><summary>Hint 3</summary>

Countries: `sorted(set(stamp["country"] for stamp in STAMPS))`. A `set`
keeps one of each.

</details>
