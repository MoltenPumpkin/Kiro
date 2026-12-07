# 028 · The Date That Wasn't

**Unit 3: The brain: logic and tests** · Assignment 28 of 100 · Type: **Debug** (2 bugs) · Time: about 45 minutes

## Mission

Files from other apps write dates every which way: `2026-12-07`,
`07/12/2026`, `7 Dec 2026`, `2026-12-07T23:30:00+01:00`. The date reader is
supposed to understand them all, but it has **2 bugs**: it mixes up days and
months, and it files late-night workouts under the wrong day. Track them
down.

## What you'll learn

- Parsing dates with `datetime.strptime` and **format codes** (`%d`, `%m`,
  `%Y`, `%b`).
- Trying several formats in turn until one works.
- **Timestamps** and **time zones**: why converting to UTC can change the
  date.

## Why it matters

Kiro imports CSV files and GPS tracks from other apps, and every one of
them writes dates differently. `backend/importers.py` tries a list of
formats, and keeps a workout's date **as it was written** (your local
day), never converted to UTC, because a run at 00:30 on Saturday should
count for Saturday.

## The concept

`datetime.strptime(text, format)` reads a date using **format codes**:

| Code | Means | Example |
|------|-------|---------|
| `%Y` | 4-digit year | `2026` |
| `%m` | month number | `12` |
| `%d` | day of the month | `07` |
| `%b` | short month name | `Dec` |

```python
from datetime import datetime
datetime.strptime("07/12/2026", "%d/%m/%Y").date()   # date(2026, 12, 7): 7 December
datetime.strptime("07/12/2026", "%m/%d/%Y").date()   # date(2026, 7, 12): 12 July!
```

The same text means different dates in different countries. Kiro reads
slashes **day first**, as most of the world does.

A **timestamp** has a date, a time and often a **time zone offset**:
`2026-12-07T00:30:00+01:00` means 00:30 in a zone one hour ahead of
**UTC** (the world's reference clock). `datetime.fromisoformat` reads it.
`.astimezone(timezone.utc)` converts it to UTC: 23:30 on the **6th**! For a
habit tracker, the day the person lived through is the one written down, so
take `.date()` without converting.

To try formats in turn, loop and catch the `ValueError` each failure
raises:

```python
for fmt in FORMATS:
    try:
        return datetime.strptime(text, fmt)
    except ValueError:
        continue          # not this one; try the next
```

## Your tasks

1. Run the checks and look at the failing cases.
2. Try a failing input yourself: `python3` inside `starter/`, then
   `from dates import parse_date` and `parse_date("03/04/2026")`.
3. Find and fix the **2 bugs** in `starter/dates.py`. Its docstring
   describes the correct behavior.

## Done when

All 14 cases in `examples/EXAMPLES.md` pass. Three of them:

| Call | Result |
|------|--------|
| `parse_date("03/04/2026")` | `'2026-04-03'` (3 April) |
| `parse_date("2026-12-07T00:30:00+01:00")` | `'2026-12-07'` |
| `parse_date("31/02/2026")` | raises `ValueError` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a `day_first=True` parameter so American files can be read too, with
`parse_date("04/03/2026", day_first=False)` giving 3 April.

## Reflect

- `25/12/2026` crashed in the starter but `03/04/2026` didn't. Which bug is
  more dangerous, the one that crashes or the one that silently gives a
  wrong answer?
- Who decides what "the right day" is for a timestamp: the computer, or the
  person?

## Hints

<details><summary>Hint 1</summary>

One bug is in the `FORMATS` list. Which format reads `25/12/2026`?

</details>

<details><summary>Hint 2</summary>

The other bug is in the timestamp branch. What does `astimezone` do to the
date?

</details>

<details><summary>Hint 3</summary>

Use `"%d/%m/%Y"` for slashes, and for timestamps return
`stamp.date().isoformat()` without converting.

</details>
