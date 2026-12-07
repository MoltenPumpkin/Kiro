# 025 · Sock Drawer Sorting

**Unit 3: The brain: logic and tests** · Assignment 25 of 100 · Type: **Refactor** · Time: about 40 minutes

## Mission

Somebody's sock drawer is a mess, and so is the code that sorts it. Every
function groups things the long way: check if the key exists, make a new
list, fetch it back, append, put it back… Tidy all of it with Python's
grouping tools, so the drawer (and the code) is neat. The checks pass now;
keep them passing.

## What you'll learn

- **Grouping** items into a dictionary of lists.
- `dict.setdefault(key, default)`.
- `collections.defaultdict` and `collections.Counter`.

## Why it matters

Grouping is the first step of almost every Kiro statistic. To get a day's
value, Kiro first groups all entries by metric and then by date. Look at
`overview()` in `backend/store.py`:
`grouped.setdefault(tracker, {}).setdefault(day, []).append(value)` is one
line doing what this assignment's starter does in eight.

## The concept

**Grouping** turns a flat list into a dictionary of lists:

```python
pets = [("rex", "dog"), ("tom", "cat"), ("fido", "dog")]
by_species = {}
for name, species in pets:          # unpack each pair into two names
    by_species.setdefault(species, []).append(name)
# {'dog': ['rex', 'fido'], 'cat': ['tom']}
```

`d.setdefault(key, default)` returns `d[key]`; if the key is missing, it
first stores `default` there. So `setdefault(species, [])` gives you *the*
list for that species, new or existing, ready to `.append`.

`defaultdict` from the `collections` module does it automatically:

```python
from collections import Counter, defaultdict

by_species = defaultdict(list)       # a missing key starts as list()
for name, species in pets:
    by_species[species].append(name)
dict(by_species)                     # turn it back into a normal dict

Counter(species for _, species in pets)   # Counter({'dog': 2, 'cat': 1})
```

`Counter` counts things. A `defaultdict(int)` starts missing keys at 0, so
`counts[key] += 1` just works. Both remember the order keys were first seen,
like a normal dict.

## Your tasks

1. Run the checks on `starter/socks.py`: they pass.
2. Rewrite each function with `setdefault`, `defaultdict` or `Counter`.
   Keep the names, parameters, docstrings and return types (return plain
   `dict`s, not `defaultdict`s).
3. Run the checks after each function. Tick `tests/CHECKLIST.md`.

## Done when

The checks still pass (all 11 cases). For example:

| Call | Result |
|------|--------|
| `group_by_color([...red, blue, red...])` | `{'red': ['ruby', 'rose'], 'blue': ['sky']}` |
| `count_by_size([])` | `{}` |
| `daily_totals([{"date": "2026-12-01", "value": None}])` | `{'2026-12-01': 0}` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Write `group_by(items, key)`, where `key` is a function (like in assignment
22), and use it to implement two of the other functions.

## Reflect

- Which tool did you prefer, `setdefault` or `defaultdict`? When would you
  pick each?
- Why convert a `defaultdict` back to a `dict` before returning it?

## Hints

<details><summary>Hint 1</summary>

The messy pattern `if key in d: lst = d[key]; lst.append(x); d[key] = lst
else: d[key] = [x]` becomes `d.setdefault(key, []).append(x)`.

</details>

<details><summary>Hint 2</summary>

`count_by_size` is `dict(Counter(sock["size"] for sock in socks))`.

</details>

<details><summary>Hint 3</summary>

`daily_totals` can reuse `entries_by_day`, then add up each day's values,
treating `None` as 0: `sum(v for v in values if v is not None)`.

</details>
