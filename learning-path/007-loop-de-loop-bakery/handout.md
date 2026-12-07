# 007 · Loop-de-Loop Bakery

**Unit 1: First steps in Python** · Assignment 7 of 100 · Type: **Build** · Time: about 30 minutes

## Mission

The Loop-de-Loop Bakery bakes cookies every day, and the owner wants a
weekly report: each day's batch, the total, the average, the busiest day and
the days off. Write it once and let a **loop** do the repetitive work.

## What you'll learn

- **`for` loops**: repeating code once for every item in a list.
- `range()`: counting through positions.
- **Accumulators**: variables that build up a total (or a best-so-far) as a
  loop runs.

## Why it matters

Almost every number Kiro shows comes from a loop over entries: the day's
total in the day editor, your best day, your number of goal days. In
`backend/store.py`, `overview()` loops over each metric's daily values to
add them up and find the best one, the same accumulator pattern you'll use
here.

## The concept

A **`for` loop** runs its indented block once for each item in a list. The
loop variable holds the current item:

```python
scores = [3, 7, 5]
for score in scores:
    print("Score:", score)
```

An **accumulator** starts before the loop and is updated inside it:

```python
total = 0
best = scores[0]
for score in scores:
    total = total + score        # or the shortcut: total += score
    if score > best:
        best = score
print(total, best)               # 15 7
```

To walk two lists side by side, loop over **positions** with `range`.
`range(3)` gives 0, 1, 2, and `len(scores)` is 3:

```python
names = ["Ana", "Bo", "Cy"]
for i in range(len(names)):
    print(names[i], "scored", scores[i])
```

`continue` inside a loop skips straight to the next item.

## Your tasks

Build `starter/bakery.py`. `days` and `batches` at the top are lists of the
same length: `batches[0]` cookies were baked on `days[0]`, and so on.

1. If the two lists have different lengths, print
   `Every day needs a batch count (D days, B counts).` and stop. (Put the
   rest inside an `else`.)
2. Print `Cookie report`, then one line per day: `Mon: 12 cookies`.
   A negative count is a mistake: print `Wed: -5 cookies?! Skipped.` and
   leave it out of everything below.
3. Count the days with exactly 0 cookies (days off).
4. If no cookies were baked at all (the total of counted days is 0), print
   `No baking this week.` Otherwise print:
   - `Total: N cookies`
   - `Average: A per day` (average over counted days, 1 decimal place)
   - `Busiest day: D (N)` (the first day with the most, if there's a tie)
5. Always finish with `Days off: N`.

## Done when

All 10 cases in `examples/EXAMPLES.md` pass. Three of them:

| days / batches | Last lines |
|----------------|------------|
| Mon–Sun / `[12, 30, 0, 24, 18, 36, 6]` | `Total: 126 cookies` / `Average: 18.0 per day` / `Busiest day: Sat (36)` / `Days off: 1` |
| Mon, Tue / `[0, 0]` | `No baking this week.` / `Days off: 2` |
| Mon, Tue, Wed / `[5, 9]` | `Every day needs a batch count (3 days, 2 counts).` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Print a bar of `*` for each day, one star per 6 cookies (`*` times
`count // 6`).

## Reflect

- Why must `total = 0` come *before* the loop, not inside it?
- Your busiest-day check uses `>` not `>=`. How does that decide ties?

## Hints

<details><summary>Hint 1</summary>

Loop with `for i in range(len(days)):` and use `days[i]` and `batches[i]`.

</details>

<details><summary>Hint 2</summary>

Keep four accumulators: `total`, `counted` (how many days were counted),
`days_off`, and the busiest day so far (its name and count, starting at
`""` and `-1`).

</details>

<details><summary>Hint 3</summary>

For a negative count, print the "Skipped" line and then `continue`, so the
rest of the loop body doesn't add it.

</details>
