# 046 · Status Code Traffic Lights

**Unit 5: The web backend** · Assignment 46 of 100 · Type: **Refactor** · Time: about 55 minutes

## Mission

The gift shop's API works, but every route is wrapped in its own tangle of
`try`/`except` blocks, each one choosing a status code by hand. Add a new
route and you have to copy the tangle again, and get it right again.
Replace them all with **one** place that turns errors into status codes,
like traffic lights: green 2xx, amber 4xx, red 5xx.

## What you'll learn

- The **status code families**: 2xx success, 4xx the client's mistake, 5xx
  the server's mistake.
- `400`, `404`, `409 Conflict` and `500 Internal Server Error`.
- Signalling problems by **raising exceptions**, including your own
  exception class.
- Catching exceptions in one central place.

## Why it matters

Open `Handler.run()` in Kiro's `backend/api.py`. Route functions never
pick an error status: they just raise. `run()` catches `ValueError` →
`400`, `LookupError` → `404`, `sqlite3.IntegrityError` → `409`, and
anything else → `500` (and prints the details for you). Every route Kiro
has gets the same, correct error handling for free.

## The concept

Status codes come in families:

| Family | Meaning | Examples |
|--------|---------|----------|
| 2xx | it worked | `200 OK`, `201 Created` |
| 4xx | the **client** asked for something wrong | `400 Bad Request`, `404 Not Found`, `405 Method Not Allowed`, `409 Conflict` (it clashes with what's there) |
| 5xx | the **server** broke | `500 Internal Server Error` |

A `500` means "our bug, not yours", so never show the details (they can
reveal secrets); log them and send a short message.

**Raise, then map in one place.** The code that finds a problem raises an
exception; one central `try` decides the status. You can make your own
exception class for a meaning Python doesn't have:

```python
class TooHot(Exception):
    """The soup is too hot to serve."""

STATUS_FOR = [(ValueError, 400), (TooHot, 409)]

def status_for(error):
    for kind, status in STATUS_FOR:
        if isinstance(error, kind):     # True for subclasses too
            return status
    return 500
```

`isinstance(error, kind)` is also true for **subclasses**: `KeyError` is a
kind of `LookupError`, and `json.JSONDecodeError` a kind of `ValueError`.
So put the more specific kinds first in the list.

## Your tasks

This is a **Refactor**: the checks already pass. Keep them passing.

1. Add `class AlreadyExists(Exception)` and a `STATUS_FOR` list mapping
   `ValueError` → 400, `LookupError` → 404, `AlreadyExists` → 409.
2. Change `answer()` so it catches *any* exception from a route, picks the
   status from `STATUS_FOR` (500 if none match), and sends
   `{"error": str(error)}`, or `{"error": "server error"}` for a 500 (with
   `traceback.print_exc()` so you still see the details).
3. Rewrite every route without `try`/`except` and without error statuses:
   raise `LookupError`, `ValueError` or `AlreadyExists` with the same message
   instead. Routes only return their success.
4. Tick off `tests/CHECKLIST.md`.

## Done when

The 12 cases in `examples/EXAMPLES.md` still pass and the checklist is
ticked. Three of them:

| Request | Answer |
|---------|--------|
| `POST /api/items` a mug that exists | `409`, `{"error": "'mug' already exists"}` |
| `GET /api/items/hat` | `404`, `{"error": "no item 'hat'"}` |
| delete every item, then `GET /api/stats/average-price` | `500`, `{"error": "server error"}` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

The last case is a real bug (an average of no prices). Fix it to answer
`{"average": null}`, and update that case's expected answer by hand.

## Reflect

- Why is a `500` the server's fault, and a `404` the client's?
- What did the refactor make easier for the *next* route someone adds?

## Hints

<details><summary>Hint 1</summary>

In `answer()`: `try: status, data = function(...)` / `except Exception as
error: status = status_for(error)` and choose `data` by whether `status ==
500`.

</details>

<details><summary>Hint 2</summary>

`get_item` becomes: `if name not in ITEMS: raise LookupError(f"no item
{name!r}")`, then `return 200, ITEMS[name]`.

</details>

<details><summary>Hint 3</summary>

`read_json()` and `check_price()` already raise `ValueError`, so routes can
just call them: no `try` needed. Use `raise AlreadyExists(f"{name!r}
already exists")` for the duplicate.

</details>
