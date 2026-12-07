# 045 · Post Office Parcels

**Unit 5: The web backend** · Assignment 45 of 100 · Type: **Extend** · Time: about 55 minutes

## Mission

The Post Office's parcel API can list parcels and show one. Now customers
want to **send** parcels (POST a new one) and **fix** a parcel's details
(PUT changes). That means reading what the client sends in the request
**body**, and refusing anything that doesn't make sense.

## What you'll learn

- Request **bodies**: `Content-Length` and `self.rfile`.
- `POST` (create) and `PUT` (update), and status `201 Created`.
- Turning bad input into `400 Bad Request` by raising `ValueError`.

## Why it matters

When you add a metric in Kiro, the page sends `POST /api/trackers` with a
JSON body; editing one sends `PUT /api/trackers/<name>`. In
`backend/api.py`, `Request.body()` reads exactly `Content-Length` bytes and
`Request.json()` decodes them and insists on a JSON object. Any
`ValueError` becomes a `400`, the same way you'll do it here.

## The concept

GET requests ask for something. **POST** sends something new, and **PUT**
replaces or changes something that exists. Both carry a **body**: the data
that comes after the headers. The client says how big it is in the
`Content-Length` header, and the server must read exactly that many bytes
from `self.rfile` (the incoming stream):

```python
length = int(self.headers.get("Content-Length") or 0)
raw = self.rfile.read(length) if length else b""
data = json.loads(raw or b"{}")              # bytes are fine for json.loads
```

Don't trust the body: it might not be JSON at all, or might be JSON but not
an object (`[1, 2]`, `"hi"`). Check it, and raise `ValueError` with a
helpful message. One `try`/`except ValueError` around the route turns every
such problem into a `400` (`json.loads` raises a kind of `ValueError` too).

A successful POST answers `201 Created` with the new thing, including the
id the server gave it. A PUT answers `200` with the updated thing.

When checking numbers from JSON, remember that `True` counts as an `int` in
Python (`isinstance(True, int)` is `True`). Rule it out first:

```python
if isinstance(size, bool) or not isinstance(size, (int, float)):
    raise ValueError("size must be a number")
```

## Your tasks

`starter/parcels.py` already has the router from assignment 44 and two GET
routes. `answer()` turns a `ValueError` into a `400 {"error": ...}`. Add:

1. `read_json(self)`: the body as a dictionary (`{}` for no body). Not JSON,
   or not an object → `ValueError`.
2. `check_parcel(data, partial)`: the cleaned parcel fields. `"to"` must be
   text (stripped, not empty); `"weight"` a number above 0 and at most 30
   (kg). Unknown keys are an error. With `partial=False` (POST) both are
   required; with `partial=True` (PUT) only the ones given are checked.
3. `POST /api/parcels` → `201` with the new parcel (next free id).
4. `PUT /api/parcels/<id>` → `200` with the updated parcel, or `404`.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Request | Answer |
|---------|--------|
| `POST /api/parcels` `{"to": "Ada", "weight": 2.5}` | `201`, `{"id": 3, "to": "Ada", "weight": 2.5}` |
| `PUT /api/parcels/1` `{"weight": 4}` | `200`, parcel 1 with weight 4 |
| `POST /api/parcels` with body `to=Ada` | `400`, `{"error": "the body must be JSON"}` |

```bash
python3 -m unittest discover -s tests -v
```

To try POST yourself, run the server and use `curl` in a second terminal:

```bash
curl -X POST -d '{"to": "Ada", "weight": 2}' http://localhost:8045/api/parcels
```

## Stretch goal

Add `DELETE /api/parcels/<id>`, answering `204 No Content` (a status with no
body at all).

## Reflect

- Why read exactly `Content-Length` bytes, not "everything"?
- Why does a PUT check only the fields it was given?

## Hints

<details><summary>Hint 1</summary>

`read_json`: read the bytes as in the concept, then `try: data =
json.loads(raw or b"{}")` / `except ValueError: raise ValueError("the body
must be JSON")`, then `if not isinstance(data, dict): raise ValueError(...)`.

</details>

<details><summary>Hint 2</summary>

`check_parcel`: start with `clean = {}`. For each unknown key, raise. If
`"to" in data` (or it's required), check and store it; the same for
`"weight"`. Return `clean`.

</details>

<details><summary>Hint 3</summary>

POST: `parcel = {"id": next_id(), **check_parcel(handler.read_json(),
False)}`, append it, `return 201, parcel`. PUT: find the parcel, then
`parcel.update(check_parcel(..., True))`.

</details>
