# 043 · Query String Quest

**Unit 5: The web backend** · Assignment 43 of 100 · Type: **Build** · Time: about 50 minutes

## Mission

Pirates want an API for their treasure: "the 3 most valuable things on
Skull Island", "anything on Turtle Bay worth at least 40 doubloons". They
ask with **query strings**: `/api/treasure?island=skull&max=3`. Build the
treasure finder, and send a polite `400` to pirates who ask nonsense.

## What you'll learn

- The parts of a **URL**: path and **query string**.
- `urllib.parse`: `urlparse` and `parse_qs`.
- **Percent-encoding** (`%20`) and `+` for spaces.
- Status `400 Bad Request` for input you can't use.

## Why it matters

Kiro's Entries page asks for `/api/entries?tracker=Water&start=2026-12-01`.
`Handler.handle_any()` in `backend/api.py` splits the URL with `urlparse`,
turns the query into a dictionary with `parse_qs`, and `get_entries` reads
`tracker`, `start` and `end` from it. That's the job you'll do here.

## The concept

A **URL** has parts:

```text
http://localhost:8043/api/treasure?island=skull&max=3
                     |-- path ---| |--- query ----|
```

The **query string** is `name=value` pairs joined by `&`. Some characters
can't appear in a URL as they are, so they're **percent-encoded**: a space
is `%20` (or `+` in a query), `&` is `%26`.

`urllib.parse` takes care of all that:

```python
from urllib.parse import urlparse, parse_qs

url = urlparse("/api/fruit?colour=dark%20red&size=big&size=small&ripe=")
url.path                                   # '/api/fruit'
parse_qs(url.query, keep_blank_values=True)
# {'colour': ['dark red'], 'size': ['big', 'small'], 'ripe': ['']}
```

`parse_qs` gives a **list** for each name, because a name can appear more
than once. Most APIs just use the first. `keep_blank_values=True` keeps
`ripe=` (as `''`) instead of silently dropping it.

Everything in a query string is **text**: `max=3` gives `'3'`, so convert
it, and answer `400 Bad Request` if you can't:

```python
try:
    size = int(query.get("size", "10"))
except ValueError:
    return 400, {"error": "size must be a whole number"}
```

## Your tasks

Write the three missing pieces of `starter/treasure.py`:

1. `parse_query(path)`: the query string as a dictionary of **first**
   values (blank values kept as `''`).
2. `search(query)`: returns `(status, data)`:
   - `island`: only loot from that island, ignoring capitals (optional).
   - `min_value`: only loot worth at least this much (optional, a whole
     number, else 400).
   - `max`: at most this many items (default 5; a whole number from 1 to
     20, else 400 with `{"error": "max must be a whole number from 1 to 20"}`).
   - The loot comes most valuable first; ties A–Z by item.
3. `do_GET`: `/api/treasure` answers with `search(parse_query(self.path))`;
   any other path is 404 `{"error": "nothing at <path>"}`.

## Done when

All 12 cases in `examples/EXAMPLES.md` pass. Three of them:

| Request | Answer |
|---------|--------|
| `GET /api/treasure?island=skull&max=3` | `200`, Skull Island's 3 best items |
| `GET /api/treasure?island=Turtle+Bay` | `200`, all of Turtle Bay's loot |
| `GET /api/treasure?max=lots` | `400`, the max error |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Accept `island` more than once (`?island=skull&island=parrot`) and return
loot from any of them.

## Reflect

- Why does `parse_qs` return lists?
- Which is better for a nonsense `max`: a `400`, or quietly using 5? Why?

## Hints

<details><summary>Hint 1</summary>

`parse_query`: `values = parse_qs(urlparse(path).query,
keep_blank_values=True)`, then `{name: value_list[0] for name, value_list in
values.items()}`.

</details>

<details><summary>Hint 2</summary>

`search`: convert `max` first (inside `try`/`except ValueError`), check
`1 <= most <= 20`, then filter `LOOT` into a new list.

</details>

<details><summary>Hint 3</summary>

Sort with `sorted(found, key=lambda thing: (-thing["value"], thing["item"]))`
and return `200, result[:most]`.

</details>
