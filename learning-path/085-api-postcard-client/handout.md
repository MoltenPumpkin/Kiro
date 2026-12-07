# 085 · API Postcard Client

**Unit 9: Imports, integrations and running for real** · Assignment 85 of 100 · Type: **Extend** · Time: about 80 minutes

## Mission

A postcard service keeps every card your friends send you, and offers them
through a JSON API: a page of postcards at a time, with a token to prove
it's you. The client fetches the first page, and that's it. Make it fetch
**every** page, cope politely when the service says "slow down" (HTTP
429), and only download postcards that are **new since last time**.

## What you'll learn

- Calling a JSON API from Python with `urllib.request`: headers, status
  codes, errors.
- **Pagination**: asking for page after page until there's no more.
- **Rate limits**: 429 Too Many Requests and the `Retry-After` header.
- **Incremental sync**: remembering where you got to.

## Why it matters

Kiro's Strava sync works exactly like this. `request_json()` in
`backend/strava.py` sends the token, turns HTTP errors into a
`StravaError` with a readable message (with a special one for 429), and
`sync()` asks for activities page by page, 100 at a time, `after` the
newest one it saw last time, which `remember_sync()` writes down.

## The concept

```python
import json
import urllib.error
import urllib.request

request = urllib.request.Request("http://localhost:8085/api/postcards?page=1",
                                 headers={"Authorization": "Bearer letmein"})
try:
    with urllib.request.urlopen(request, timeout=10) as response:
        data = json.load(response)
except urllib.error.HTTPError as error:      # 4xx and 5xx answers land here
    error.code                               # 401, 429...
    error.headers.get("Retry-After")         # "2", if the server sent one
    json.load(error)                         # an error answer has a body too
```

**Pagination.** APIs hand out big lists a page at a time. The simplest
loop: page 1, 2, 3... until a page comes back empty.

```python
page, everything = 1, []
while True:
    items = get_page(page)
    if not items:
        break
    everything += items
    page += 1
```

**429 Too Many Requests** means "you're going too fast". A polite client
waits as long as `Retry-After` says (in seconds), then tries again, but
not forever: give up after a few tries.

**Incremental sync.** Instead of downloading everything every time, keep
a note of the newest postcard you've seen (in a small JSON file) and ask
only for those after it: `?after=ID`.

## Your tasks

`starter/postcards.py` has `ApiError`, `get_json()` (one try, no 429
handling), `fetch_page()` and a `fetch_all()` that only gets page 1.
`starter/fake_api.py` is the postcard service; run it with
`python3 fake_api.py` (port 8085) and try
`python3 postcards.py http://localhost:8085 letmein`. Extend the client:

1. `fetch_all(base, token)`: every page, until an empty one.
2. `get_json()`: on a 429, wait `Retry-After` seconds (`time.sleep`, 1 if
   it's missing) and try again, up to 3 tries in all. Still 429 after
   that: `ApiError("429: too many requests, try again later")`.
3. `fetch_page(base, token, page, after=0)`: add `&after=N` when `after`
   is above 0.
4. `sync(base, token, state_file)`: read `{"last_id": N}` from the state
   file (missing or broken: 0), fetch every page after it, write the
   newest id back (keep the old one if nothing is new), and return the new
   postcards.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Result |
|-------|--------|
| `fetch_all` with 7 postcards on the server | all 7, from 3 page requests plus 1 empty one |
| page 2 answers 429 once | the client waits, asks again, gets all 7 |
| `sync`, then 2 new postcards arrive, then `sync` again | the second sync returns only the 2 new ones |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Stop early, without the extra request, when a page has fewer postcards
than a full page (3).

## Reflect

- Why save the state **after** the download has worked, and not before?
- What should happen if the service deletes a postcard you've already
  synced?

## Hints

<details><summary>Hint 1</summary>

Wrap the request in `for attempt in range(3):` and `continue` after
sleeping on a 429; anything else raises straight away.

</details>

<details><summary>Hint 2</summary>

`float(error.headers.get("Retry-After") or 1)` copes with the header
being missing.

</details>

<details><summary>Hint 3</summary>

```python
try:
    with open(state_file, encoding="utf-8") as file:
        last_id = json.load(file)["last_id"]
except (OSError, ValueError, KeyError, TypeError):
    last_id = 0
```

</details>
