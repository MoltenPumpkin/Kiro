# 038 · JSON in a Jar Column

**Unit 4: Storing data with SQLite** · Assignment 38 of 100 · Type: **Refactor** · Time: about 50 minutes

## Mission

The Pixel Quest game stores each player's settings in six columns:
volume, music, theme, language, difficulty and hints. Every new setting
means another column, another migration, and another copy-pasted `if` in
three functions. Replace the six columns with **one JSON column** that
stores only the settings a player changed, and fills in the rest from
defaults. The game must behave exactly the same.

## What you'll learn

- Storing a dictionary as JSON text in a single column.
- **Defaults**: storing only what differs, and merging with `{**a, **b}`.
- Replacing repeated `if`/`elif` branches with data (dictionaries).
- Validating all the input *before* writing anything.

## Why it matters

Kiro does exactly this. Each metric's display options (goal, aggregate,
colour of the chart, position) live in the `settings` column of the
`trackers` table, as JSON. `full_settings()` in `backend/store.py` fills in
`DEFAULT_SETTINGS` with `{**DEFAULT_SETTINGS, **stored}`. Adding a setting
to Kiro needs no migration at all.

## The concept

A text column can hold JSON (assignment 18):

```python
con.execute("UPDATE robots SET parts = ? WHERE name = ?", (json.dumps({"arms": 4}), "Robo"))
parts = json.loads(con.execute("SELECT parts FROM robots WHERE name = ?", ("Robo",)).fetchone()[0])
```

Store **only what's different** from the defaults, and merge on the way
out. In `{**a, **b}`, keys from `b` win:

```python
DEFAULTS = {"arms": 2, "legs": 2, "colour": "silver"}
stored = {"arms": 4}
{**DEFAULTS, **stored}      # {'arms': 4, 'legs': 2, 'colour': 'silver'}
```

A trade-off: SQL can't easily search *inside* JSON text, so keep anything
you need to filter or sort by in a real column.

Repeated branches often turn into a dictionary lookup:

```python
SIZES = {"cat": ("small", "medium"), "dog": ("small", "medium", "large")}
if size not in SIZES[animal]:
    raise ValueError(f"no {size} {animal}s")
```

## Your tasks

This is a **Refactor**: the checks already pass. Keep them passing.

1. Change `create_tables` so `players` has just `name` and `settings TEXT
   NOT NULL DEFAULT '{}'`.
2. Add a `DEFAULTS` dictionary, and rewrite `get_settings` as a merge.
3. Rewrite `change_settings`: check every change first (unknown key →
   `KeyError`, bad value → `ValueError`), then save the merged JSON once.
   Use a dictionary for the allowed choices instead of an `if` per key.
4. Rewrite `reset` (it's now one tiny `UPDATE`).
5. Tick off `tests/CHECKLIST.md`.

## Done when

The 11 cases in `examples/EXAMPLES.md` still pass and the checklist is
ticked. Three of them:

| Steps | Results |
|-------|---------|
| add Ada | `{'volume': 7, 'music': True, 'theme': 'light', ...}` |
| change Ada's volume to 3 and theme to dark | the full settings, with those two changed |
| change Ada's colour | `{'error': 'KeyError'}` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a seventh setting, `"subtitles": False`. Count how many lines you
needed to change, then imagine doing it in the old version.

## Reflect

- Why store only the changed settings instead of all six?
- What's one thing that got *harder* with a JSON column?

## Hints

<details><summary>Hint 1</summary>

`get_settings`: fetch `settings`, raise `LookupError` for no row, then
`return {**DEFAULTS, **json.loads(row[0])}`.

</details>

<details><summary>Hint 2</summary>

Write a helper `checked(key, value)` that raises or returns the value to
store: `bool(value)` for music and hints, the value itself for the rest.
`CHOICES = {"theme": ("light", "dark"), "difficulty": ("easy", "normal", "hard")}`.

</details>

<details><summary>Hint 3</summary>

`change_settings`: `stored = json.loads(...)`, then `for key, value in
changes.items(): stored[key] = checked(key, value)`, then one `UPDATE
players SET settings = ?` with `json.dumps(stored)`, then commit.

</details>
