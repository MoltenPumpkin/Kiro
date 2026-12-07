# 018 · The JSON Jar of Secrets

**Unit 2: Programs that remember** · Assignment 18 of 100 · Type: **Debug** (1 bug) · Time: about 35 minutes

## Mission

The Jar of Secrets keeps everyone's best game scores in a file, so they
survive until next time. But players complain: after a restart, the jar says
it's "damaged" and every score is gone. There is **one** bug. Find it, fix
it, and save the high scores!

## What you'll learn

- **JSON**: a text format for saving lists and dictionaries.
- `json.dumps` (data → text) and `json.loads` (text → data).
- Why `str(data)` is **not** the same as JSON.
- Catching a `json.JSONDecodeError` for a damaged file.

## Why it matters

JSON is how Kiro's web page and server talk: every request and answer is
JSON text, made with `json.dumps` in `backend/api.py` and read with
`JSON.parse` in the browser. Kiro also stores each metric's settings as a
small JSON text in the database. Saving data in a format other programs can
read back is a skill you'll use everywhere.

## The concept

**JSON** (JavaScript Object Notation) writes data as text. It looks a lot
like Python, with a few differences: strings always use **double quotes**,
and `True`/`False`/`None` are written `true`/`false`/`null`.

```python
import json

data = {"name": "Ana", "scores": [3, 5], "admin": False}
text = json.dumps(data)        # '{"name": "Ana", "scores": [3, 5], "admin": false}'
back = json.loads(text)        # the dictionary again
json.dumps(data, indent=2, sort_keys=True)   # pretty, one item per line, keys sorted
```

`str(data)` *looks* similar, but it's Python's own way of showing data:

```python
str(data)    # "{'name': 'Ana', 'scores': [3, 5], 'admin': False}"
json.loads(str(data))    # json.decoder.JSONDecodeError: single quotes aren't JSON!
```

Text that isn't valid JSON makes `json.loads` raise `json.JSONDecodeError`.

**Debug tip: look at the file.** When saved data comes back wrong, open the
file the program wrote. Is it what you expected?

## Your tasks

1. Run `starter/jar.py`, type `add ana 50`, then `reload`, then `show`. The
   score disappears!
2. Open the `scores.json` it wrote, and compare it with what
   `save_scores`'s docstring promises.
3. Find and fix the **one** bug. Don't change anything else.
4. Run the checks until they pass.

## Done when

All 10 cases in `examples/EXAMPLES.md` pass. They check the output **and**
the exact contents of `scores.json`. Three of them:

| scores.json before | You type | Result |
|--------------------|----------|--------|
| (no file) | `add ana 50`, `quit` | the file is `{` / `  "ana": 50` / `}` |
| `{"ana": 40}` | `add ana 50`, `reload`, `show` | `Reloaded 1 scores.` then `1. ana 50` |
| `{'ana': 40}` (not JSON!) | `show` | `scores.json is damaged; starting fresh.` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Keep a list of each player's last 5 scores, not just the best:
`{"ana": [40, 50, 38]}`. `json.dumps` handles nested lists for free.

## Reflect

- Why did the starter's file *look* fine at a glance but fail to load?
- The damaged-file message hid the real problem. Is quietly "starting fresh"
  a good idea? What else could the program do?

## Hints

<details><summary>Hint 1</summary>

Adding and showing work fine within one run. The trouble starts when the
file is read back: look at the functions that touch `scores.json`.

</details>

<details><summary>Hint 2</summary>

Open `scores.json` after an `add`. Single quotes: is that JSON?

</details>

<details><summary>Hint 3</summary>

`save_scores` should write `json.dumps(scores, indent=2, sort_keys=True)`
followed by a newline, as its docstring says.

</details>
