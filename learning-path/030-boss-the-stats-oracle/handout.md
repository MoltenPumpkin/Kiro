# 030 · BOSS: The Stats Oracle

**Unit 3: The brain: logic and tests** · Assignment 30 of 100 · Type: **Extend** (boss level) · Time: about 75 minutes

## Mission

The Stats Oracle looks at a metric's entries and reveals its secrets: the
total, the average, the best and worst days, how many days hit the goal,
your current and longest streaks, and the most recent value. Half of the
oracle works. Complete its vision. This is a mini version of the function
behind Kiro's Insights page.

## What you'll learn

This boss level combines **tests** (21), **dispatch** (22), **date
algorithms** (23), **grouping** (25) and **careful handling of missing
values** into one function. The new skill is **reading and extending a
larger piece of code**: finding the helpers that already exist and reusing
them instead of writing everything again.

## Why it matters

This is a simplified copy of `overview()` in `backend/store.py`, the one
function that feeds both of Kiro's main pages. The helpers here,
`aggregate`, `is_done` and `streaks`, are copied from Kiro with only small
changes. When you finish, you'll understand every number on Kiro's Insights
page.

## The concept

**Reusing helpers.** Before writing code, read what's already there. This
starter has four helpers:

- `aggregate(values, how)`: one day's entries → the day's value (like
  assignment 22).
- `is_done(kind, value)`: whether a day counts as done: a yes for yes/no, a
  non-zero count, any number at all.
- `streaks(done_dates, today)`: `(current, longest)`, with the grace rule
  from assignment 23.
- `daily_values(entries, how)`: `{date: value}` in date order (grouping,
  like assignment 25).

**All-time versus in-range.** Some stats only look at the chosen range
(`start` to `end`, like "this year"): total, average, best, lowest, done
days, goal days. Streaks look at **all** the data, because a streak that
started last year still counts.

**Missing values.** A day can exist but have no value (an entry without a
number). Leave those out of totals and averages, and use `default=` with
`max`/`min` to get `None` instead of a crash for empty data:

```python
max([], default=None)      # None
```

## Your tasks

`overview(entries, metric, start, end, today)` in `starter/oracle.py`
already returns `days`, `total` and `average`. Add the rest of the keys,
exactly as named in the docstring:

1. `best` and `lowest`: the largest and smallest daily value in range
   (`None` if there are none).
2. `done_days` and `goal_days` (in range). Goal days are `0` when the metric
   has no goal.
3. `current_streak` and `longest_streak` (all time, over done days).
4. `latest`: `{"date": ..., "value": ...}` for the most recent day with a
   value up to `end`, or `None`.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them check:

- water (sum, goal 2) over a week: total `10.5`, best `3`, goal days `3`,
  current streak `2`;
- a yes/no metric: done days count the yes days only;
- no entries at all: every value is `0` or `None`, and nothing crashes.

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add `weekday_average`: the average value for each day of the week
(`{"Mon": 2.1, ...}`). Which weekday is your best?

## Reflect

- Why do streaks use all the data while totals use only the range?
- Which helper saved you the most work?

## Hints

<details><summary>Hint 1</summary>

`values` (the in-range values without `None`) is already there. `best` is
`max(values, default=None)`.

</details>

<details><summary>Hint 2</summary>

Done days in range: `sum(1 for v in values if is_done(kind, v))`. For
streaks, build `done_dates` from **all** of `daily`, not just the range.

</details>

<details><summary>Hint 3</summary>

`latest`: the largest date in `daily` that's `<= end` and has a value:
`max((d for d in daily if d <= end and daily[d] is not None), default=None)`.

</details>
