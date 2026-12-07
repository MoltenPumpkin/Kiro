# Examples: 017 The Calendar Time Machine

Each case calls one function from `timemachine.py`. Dates are ISO strings.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A Monday | `weekday_name('2026-12-07')` | `'Monday'` |
| Ten days on | `add_days('2026-03-14', 10)` | `'2026-03-24'` |
| Two weeks back | `add_days('2026-03-14', -14)` | `'2026-02-28'` |
| Days until Christmas | `days_between('2026-03-14', '2026-12-25')` | `286` |
| In the future | `days_until('2026-12-25', '2026-12-07')` | `'in 18 days'` |
| In the past | `days_until('2026-12-01', '2026-12-07')` | `'6 days ago'` |
| Week start of a Thursday | `week_start('2026-12-10')` | `'2026-12-07'` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Across the new year | `add_days('2026-12-30', 5)` | `'2027-01-04'` |
| A leap day | `weekday_name('2024-02-29')` | `'Thursday'` |
| Tomorrow | `days_until('2026-12-08', '2026-12-07')` | `'tomorrow'` |
| A Monday is its own week start | `week_start('2026-12-07')` | `'2026-12-07'` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| A date that doesn't exist | `add_days('2026-02-30', 1)` | raises `ValueError` |
| American-style date | `weekday_name('12/07/2026')` | raises `ValueError` |
| Not a date at all | `days_between('yesterday', '2026-12-07')` | raises `ValueError` |
