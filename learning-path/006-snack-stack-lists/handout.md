# 006 · Snack Stack

**Unit 1: First steps in Python** · Assignment 6 of 100 · Type: **Build** · Time: about 30 minutes

## Mission

You keep your snacks in a tall stack: new snacks go on top, and you always
eat from the top. Build a program that adds a snack, reports the stack, and
eats the top one.

## What you'll learn

- **Lists**: an ordered collection of values, like `["apple", "cheese"]`.
- **Indexing**: getting one item with `[0]` or `[-1]`.
- List actions: `.append()`, `.pop()`, `len()` and `in`.

## Why it matters

Kiro handles lots of lists: the list of your metrics, a day's entries, the
365 values in a year's heatmap. When Kiro's API sends your entries to the
page, it sends a **list** of them (`list_entries` in `backend/store.py`),
and the page loops over it to draw each row.

## The concept

A **list** holds several values in order, inside square brackets:

```python
planets = ["mercury", "venus", "earth"]
```

Each item has a position called its **index**, counting from **0**:

| Code | Result |
|------|--------|
| `planets[0]` | `"mercury"` (the first item) |
| `planets[2]` | `"earth"` |
| `planets[-1]` | `"earth"` (negative counts from the end) |
| `len(planets)` | `3` |
| `"venus" in planets` | `True` |
| `planets[3]` | crash: `IndexError` (there's no 4th item) |

Lists can change:

```python
planets.append("mars")     # add to the end: [..., "earth", "mars"]
last = planets.pop()       # remove the last item and give it back: "mars"
print(planets)             # ['mercury', 'venus', 'earth']
```

An **empty list** is `[]`. Asking an empty list for `[0]` or `.pop()`
crashes, so check `len(...) == 0` first.

## Your tasks

Build `starter/snacks.py`. The stack starts as the `snacks` list at the top
(the bottom of the stack is the first item; the top is the last).

1. Print `Snack stack: ` followed by the list, for example
   `Snack stack: ['apple', 'crackers', 'cheese']`.
2. Ask `New snack? ` and strip spaces from the answer. If it's empty, print
   `A snack needs a name! Nothing added.` Otherwise add it to the top and
   print `Added S. Now: ` followed by the list.
3. If the stack is now empty, print `The stack is empty.` and stop.
   Otherwise print:
   - `Bottom snack: B`
   - `Top snack: T`
   - `Snacks in stack: N`
   - then eat the top snack: `You eat the T. Yum!`
   - then `Left: ` followed by the list.
4. Last, if `"cheese"` is still in the stack, print
   `Good news: there's still cheese.`

## Done when

All 10 cases in `examples/EXAMPLES.md` pass. Three of them:

| snacks | You type | Key lines |
|--------|----------|-----------|
| `['apple', 'crackers', 'cheese']` | `popcorn` | `Top snack: popcorn`, `You eat the popcorn. Yum!`, then the cheese line |
| `[]` | `grapes` | `Bottom snack: grapes`, `Top snack: grapes`, `Left: []` |
| `[]` | (just Enter) | `A snack needs a name! Nothing added.` then `The stack is empty.` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Print the stack as a tower, top snack first, using `snacks[::-1]` (a slice
that reverses a list). What does `[::2]` do?

## Reflect

- Why do computers count from 0? (Think: "how many steps from the start?")
- Which line would crash on an empty stack if you removed the length check?

## Hints

<details><summary>Hint 1</summary>

Printing a list inside an f-string shows it with brackets and quotes:
`print(f"Left: {snacks}")`.

</details>

<details><summary>Hint 2</summary>

`.pop()` gives back the item it removed. Store it: `eaten = snacks.pop()`.

</details>

<details><summary>Hint 3</summary>

Check `len(snacks) == 0` *after* the snack may have been added, using
`if ... else`, and put all of step 3 inside the `else`. The cheese check
comes after that, not indented.

</details>
