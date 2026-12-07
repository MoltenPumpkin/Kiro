# 008 · The Dictionary of Moods

**Unit 1: First steps in Python** · Assignment 8 of 100 · Type: **Debug** (1 bug) · Time: about 30 minutes

## Mission

The Dictionary of Moods turns a feeling into a little face, gives advice,
and counts the moods of your week. But something is off: no matter how many
happy days you had, the weekly count always says 1. Find the **one** bug and
fix it.

## What you'll learn

- **Dictionaries**: values looked up by a **key** instead of a position.
- `.get(key, default)`: looking up a key that might be missing.
- Counting things with a dictionary.
- How to **debug**: reproduce the problem, find the line, fix it, re-check.

## Why it matters

Kiro is full of dictionaries. Every metric's settings (`{"color": ...,
"goal": ...}`) is a dictionary, and so is every entry the API sends. To work
out each day's value, `backend/store.py` builds a dictionary that maps a
date to a value, with exactly the counting pattern in this program.

## The concept

A **dictionary** (`dict`) stores **key: value** pairs in curly braces:

```python
capitals = {"france": "paris", "japan": "tokyo"}
capitals["japan"]                # "tokyo"
capitals["peru"] = "lima"        # add (or replace) a pair
"france" in capitals             # True  (checks the keys)
capitals["spain"]                # crash: KeyError, no such key
capitals.get("spain", "?")       # "?"   (a default instead of a crash)
```

Looping over a dictionary gives you its keys, in the order they were added:

```python
for country in capitals:
    print(country, capitals[country])
```

**Counting** with a dictionary: start with `{}`, and for each item add one
to its count. `.get(item, 0)` gives 0 the first time an item is seen:

```python
fruit = ["fig", "kiwi", "fig"]
counts = {}
for f in fruit:
    counts[f] = counts.get(f, 0) + 1
print(counts)                    # {'fig': 2, 'kiwi': 1}
```

**Debugging** is detective work: run the program with an input that shows
the problem, compare what you get with what you expected, then read the code
line by line and ask "what is this variable now?". Adding a temporary
`print(...)` inside a loop is a perfectly good way to look.

## Your tasks

1. Run `starter/moods.py` and type `happy`. Look at the "This week" counts:
   the `week` list has `happy` three times.
2. Run the checks and read which cases fail.
3. Find the bug (there's exactly **one**) and fix it with a small change.
   Don't rewrite the program.
4. Re-run the checks until they all pass.

## Done when

All 10 cases in `examples/EXAMPLES.md` pass. Three of them:

| week | You type | Key lines |
|------|----------|-----------|
| happy, sad, happy, sleepy, excited, happy, angry | `happy` | `happy: (^_^)`, `  happy: 3`, `Most common: happy` |
| (empty) | `sleepy` | `This week:` with no counts, then `Most common: none` |
| happy, sad | (just Enter) | `Say how you feel next time!` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add two moods of your own to both dictionaries, and print the week as faces:
`(^_^) (;_;) (^_^) ...`.

## Reflect

- Which input showed the bug most clearly? How did you narrow it down to one
  line?
- What would `counts[m] += 1` do the first time a mood is seen?

## Hints

<details><summary>Hint 1</summary>

The faces and advice are right. The wrong numbers are in the weekly count,
so look at the loop that fills `counts`.

</details>

<details><summary>Hint 2</summary>

Put `print(m, counts)` inside that loop and run it. Does the count for
`happy` ever go above 1?

</details>

<details><summary>Hint 3</summary>

Each time a mood is seen, its count should become *its old count plus one*,
not just 1. Compare with the fruit example above.

</details>
