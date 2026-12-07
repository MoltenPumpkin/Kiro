# 023 · The Case of the Broken Streak

**Unit 3: The brain: logic and tests** · Assignment 23 of 100 · Type: **Debug** (2 bugs) · Time: about 45 minutes

## Mission

A streak is the number of days in a row you've met your goal, and losing
one hurts. Users are furious: their streaks reset to 0 every morning, and
crash on the 1st of the month! The streak counter has **2 bugs**. Detective,
take the case.

## What you'll learn

- An **algorithm** over dates: walking back one day at a time.
- Using a **set** for fast "have I seen this?" checks.
- Debugging with **failing cases**: let the checks point you at the bug.

## Why it matters

Streaks are one of Kiro's favorite stats. `streaks()` in `backend/store.py`
walks back day by day from today, with a grace rule: if today isn't done
*yet*, the streak still counts up to yesterday (the day isn't over!). These
are exactly the two places where this assignment's bugs hide.

## The concept

An **algorithm** is a step-by-step recipe. The current streak is:

1. Start at today. If today isn't done yet, start at yesterday instead.
2. While the day you're on is done: count it, then step back one day.

A **set** is a collection with no duplicates, and `x in my_set` is instant
even for thousands of items (for a list, Python checks every item):

```python
seen = set(["2026-12-05", "2026-12-06"])
"2026-12-06" in seen       # True
```

Stepping back a day must cross month and year ends correctly. That's what
`timedelta` does:

```python
from datetime import date, timedelta
date(2026, 3, 1) - timedelta(days=1)     # date(2026, 2, 28)
```

Doing it by hand is a classic mistake. `day.replace(day=day.day - 1)`
changes only the day number, so on the 1st it asks for day 0 and crashes.

**Debugging by cases**: run the checks, pick the simplest failing case, and
call the function yourself with that input in `python3`:

```text
>>> from streaks import current_streak
>>> current_streak(["2026-12-06"], "2026-12-07")
0        # expected 1: yesterday's streak should still count
```

## Your tasks

1. Run the checks and read which cases fail.
2. Reproduce one failing case in the Python prompt (`python3` inside
   `starter/`).
3. Find and fix the **2 bugs** in `starter/streaks.py`. Change only what's
   wrong. `longest_streak` is correct, and can show you how it should be
   done.

## Done when

All 13 cases in `examples/EXAMPLES.md` pass. Three of them:

| Call | Result |
|------|--------|
| `current_streak(["2026-12-05", "2026-12-06", "2026-12-07"], "2026-12-07")` | `3` |
| `current_streak(["2026-12-05", "2026-12-06"], "2026-12-07")` | `2` (today isn't over yet) |
| `current_streak(["2026-11-30", "2026-12-01"], "2026-12-01")` | `2` (across the month end) |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add `best_month(days)`, which returns the `"YYYY-MM"` with the most done
days.

## Reflect

- Which bug would have been caught by a test on the 1st of a month? Which by
  a test in the morning?
- Why does the algorithm turn the list into a set first?

## Hints

<details><summary>Hint 1</summary>

One bug is in how the function steps back a day. Compare it with
`longest_streak`, which uses `timedelta`.

</details>

<details><summary>Hint 2</summary>

The other bug is in the grace rule at the start of `current_streak`. Read
its docstring: what should happen if today isn't done?

</details>

<details><summary>Hint 3</summary>

If today isn't in `done`, step back to yesterday, and keep going rather than
returning 0.

</details>
