# 015 · Comprehension Compression Co.

**Unit 2: Programs that remember** · Assignment 15 of 100 · Type: **Refactor** · Time: about 35 minutes

## Mission

Comprehension Compression Co. squashes long code into short, clear code
without changing what it does. Your first customer is a packing-list program
full of five-line loops that each build one list. Compress every one of them
into a single line, and keep every check green.

## What you'll learn

- **List comprehensions**: `[expression for item in items if condition]`.
- **Dict comprehensions**: `{key: value for item in items}`.
- `sum(...)` with a comprehension-style expression inside.
- When a comprehension makes code clearer, and when it doesn't.

## Why it matters

Kiro uses comprehensions everywhere it turns one list into another, like
the list of all metric names, or every entry's value for a day. For example,
`backend/store.py` builds lists of dictionaries from database rows with one
comprehension each, which is shorter and harder to get wrong than a loop.

## The concept

A very common loop builds a new list:

```python
squares = []
for n in [1, 2, 3, 4]:
    if n % 2 == 0:
        squares.append(n * n)
```

A **list comprehension** says the same in one line:

```python
squares = [n * n for n in [1, 2, 3, 4] if n % 2 == 0]      # [4, 16]
```

Read it as "**n times n**, **for each n** in the list, **if** n is even".
The `if` part is optional.

A **dict comprehension** builds a dictionary:

```python
ages = {"ana": 31, "bo": 27}
next_year = {name: age + 1 for name, age in ages.items()}  # {'ana': 32, 'bo': 28}
```

`.items()` gives each key and value together. `sum`, `max`, `min` and `len`
accept a comprehension directly, without the square brackets:

```python
total = sum(n * n for n in [1, 2, 3])   # 14
```

Comprehensions are great for "make a list from a list". When the logic needs
several steps, prints or `break`, a normal loop is clearer.

## Your tasks

1. Run the checks on `starter/packing.py`. They pass.
2. Rewrite each function's body as a single `return` line using a
   comprehension, `sum`, or `len`. Keep the names, parameters and docstrings.
3. Run the checks after each function. Tick `tests/CHECKLIST.md`.

## Done when

The checks still pass (all 11 cases), for example:

| Call (with the sample `ITEMS`) | Result |
|--------------------------------|--------|
| `unpacked_names(ITEMS)` | `['tent', 'stove']` |
| `weights(ITEMS)` | `{'tent': 2.4, 'stove': 0.9, 'map': 0.1, ...}` |
| `total_weight([])` | `0` |

Every function body is a single line, and `tests/CHECKLIST.md` is ticked.

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Write `by_first_letter(items)` returning a dict like
`{"t": ["tent", "torch"], ...}`. Can it be one line? Should it be?

## Reflect

- Which comprehension was hardest to read? Would you keep it, or go back to
  a loop?
- `heavy_items` keeps the original order. Why does that matter to the
  checks?

## Hints

<details><summary>Hint 1</summary>

The pattern: `result = []`, `for x in xs: if cond: result.append(expr)`,
`return result` becomes `return [expr for x in xs if cond]`.

</details>

<details><summary>Hint 2</summary>

`packed == False` reads better as `not item["packed"]`.

</details>

<details><summary>Hint 3</summary>

`packed_count` can be `len([...])` or `sum(1 for item in items if
item["packed"])`.

</details>
