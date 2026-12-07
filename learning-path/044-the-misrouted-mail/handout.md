# 044 · The Misrouted Mail

**Unit 5: The web backend** · Assignment 44 of 100 · Type: **Debug** (2 bugs) · Time: about 55 minutes

## Mission

The mail room got a fancy new **router**: each handler function says which
addresses it handles, and the router sends every request to the right one.
Except it doesn't. Ask for entry 7 and you get *all* the entries. Ask for
"latest" and you get all of them again. Fix the first bug and every single
entry is "not found". Find the **2** bugs.

## What you'll learn

- **Routing**: choosing a function from the method and path.
- A **decorator** that registers functions in a list.
- Regular expressions with **named groups** (`(?P<name>...)`) and **anchors**
  (`^` and `$`).
- Status `405 Method Not Allowed`.

## Why it matters

This is Kiro's router. In `backend/api.py`, every route is a function with
`@route("GET", "/api/entries")` above it. `route()` compiles the pattern as
`f"^{pattern}$"` and adds it to `ROUTES`, and `handle_any()` loops over
`ROUTES` to find the match, passing the named groups as arguments.

## The concept

A long `if`/`elif` on paths gets messy. A **router** keeps a list of
`(method, pattern, function)` and picks the first match.

A **decorator** is a function that receives the function written below it.
This one just records it in a list and gives it back unchanged:

```python
COMMANDS = []

def command(word):
    def register(function):
        COMMANDS.append((word, function))
        return function
    return register

@command("hello")             # same as: say_hi = command("hello")(say_hi)
def say_hi():
    return "Hi!"
```

Patterns are regular expressions (assignment 27). A **named group**
`(?P<number>\d+)` captures part of the path, and `match.groupdict()` gives
`{"number": "7"}`. Note: captured text is always a **string**.

**Anchors** matter. `re.match` only checks that the pattern matches at the
**start**: `re.match(r"/api/cats", "/api/cats/7")` succeeds, because the
pattern is a prefix of the path. To match the **whole** path, anchor it:
`^` means "the start" and `$` "the end": `re.match(r"^/api/cats$",
"/api/cats/7")` is `None`.

If a path matches a route but the method doesn't (DELETE where only GET
exists), the right answer is `405 Method Not Allowed`, not `404`.

## Your tasks

1. Run the checks and read the failing cases.
2. Find the bug in `route()` in `starter/router.py` that sends
   `/api/entries/7` to the list.
3. Then find why every single entry is "not found".
4. Don't change the order of the routes or the patterns' text.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Request | Answer |
|---------|--------|
| `GET /api/entries/2` | `200`, entry 2 |
| `GET /api/entries/latest` | `200`, the newest entry |
| `POST /api/entries` | `405`, `{"error": "method not allowed"}` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Make `dispatch` also answer `HEAD` requests using the `GET` route.

## Reflect

- Why did `/api/entries/latest` also go wrong, and why did fixing the anchor
  fix it?
- Where else could "a number that's really a string" bite you?

## Hints

<details><summary>Hint 1</summary>

Print the patterns in `ROUTES`. Would `^/api/entries` match
`/api/entries/7`? Would `^/api/entries$`?

</details>

<details><summary>Hint 2</summary>

In `route()`, compile `f"^{pattern}$"`. Now look at what `get_entry`
compares: `entry["id"]` is an `int`. What is `entry_id`?

</details>

<details><summary>Hint 3</summary>

`groupdict()` values are strings: `"2" == 2` is `False`. Convert with
`int(entry_id)` in the route functions that look up an id.

</details>
