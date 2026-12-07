# 017 · The Calendar Time Machine

**Unit 2: Programs that remember** · Assignment 17 of 100 · Type: **Build** · Time: about 40 minutes

## Mission

You've built a time machine! It can jump forwards and backwards any number
of days, tell you the day of the week you've landed on, and say how far away
any date is. Build its control panel out of Python's `date` tools.

## What you'll learn

- The `datetime` module: `date` and `timedelta`.
- **ISO dates**: the `YYYY-MM-DD` format, and converting to and from it.
- Date arithmetic: adding days, and the days between two dates.
- Which weekday a date is.

## Why it matters

Dates are the backbone of Kiro: every entry has one, every heatmap is a
grid of days, and every streak walks backwards day by day. Kiro stores dates
as ISO text like `2026-12-07`, and `web/js/util.js` and `backend/store.py`
both have little helpers to add days and turn text into dates, exactly the
toolkit you'll build here.

## The concept

`datetime` is a module that comes with Python. A `date` is a calendar day:

```python
from datetime import date, timedelta

launch = date(2026, 3, 14)                 # year, month, day
launch = date.fromisoformat("2026-03-14")  # the same, from ISO text
launch.isoformat()                         # "2026-03-14"
launch.year, launch.month, launch.day      # 2026, 3, 14
```

**ISO format** (`YYYY-MM-DD`) is the international standard. Its nice
property: sorting ISO strings alphabetically also sorts them by date.
`date.fromisoformat` raises a `ValueError` for text that isn't a real date,
like `"2026-02-30"`.

A `timedelta` is a length of time. Adding one to a date moves it;
subtracting two dates gives one:

```python
launch + timedelta(days=10)      # date(2026, 3, 24)
launch - timedelta(days=14)      # date(2026, 2, 28)  (month ends handled for you)
(date(2026, 12, 25) - launch).days    # 286
```

`.weekday()` numbers the days of the week: Monday is `0`, Sunday is `6`.

## Your tasks

Fill in the five functions in `starter/timemachine.py`. They all take and
return ISO strings (not `date` objects), so they're easy to test:

1. `weekday_name(day)`: `"Monday"` … `"Sunday"` (use the `DAYS` list).
2. `add_days(day, n)`: the date `n` days later (or earlier, if `n` is
   negative).
3. `days_between(start, end)`: how many days from `start` to `end`
   (negative if `end` is earlier).
4. `days_until(target, today)`: `"today"`, `"tomorrow"`, `"yesterday"`,
   `"in N days"` or `"N days ago"`.
5. `week_start(day)`: the Monday of that date's week.

## Done when

All 14 cases in `examples/EXAMPLES.md` pass. Three of them:

| Call | Result |
|------|--------|
| `weekday_name("2026-12-07")` | `'Monday'` |
| `add_days("2026-12-30", 5)` | `'2027-01-04'` |
| `add_days("2026-02-30", 1)` | raises `ValueError` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Write `age_on(birthday, day)` that returns someone's age in whole years on a
given day. (Careful with birthdays later in the year!)

## Reflect

- Why is it handy that ISO date strings sort in date order?
- Why let the `date` type do month lengths and leap years, rather than
  counting days yourself?

## Hints

<details><summary>Hint 1</summary>

Every function starts the same way: `d = date.fromisoformat(day)`. Invalid
dates then raise `ValueError` by themselves.

</details>

<details><summary>Hint 2</summary>

`days_until` works out `n = days_between(today, target)` first, then picks
the wording with `if n == 0`, `n == 1`, `n == -1`, `n > 1`, and else. `abs(n)`
removes the minus sign.

</details>

<details><summary>Hint 3</summary>

`week_start`: subtract as many days as the weekday number:
`d - timedelta(days=d.weekday())`.

</details>
