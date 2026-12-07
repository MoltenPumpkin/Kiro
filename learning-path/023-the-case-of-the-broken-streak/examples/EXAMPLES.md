# Examples: 023 The Case of the Broken Streak

Each case calls `current_streak(days, today)` or `longest_streak(days)` from `streaks.py`.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Three days ending today | `current_streak(['2026-12-05', '2026-12-06', '2026-12-07'], '2026-12-07')` | `3` |
| Today isn't done yet | `current_streak(['2026-12-05', '2026-12-06'], '2026-12-07')` | `2` |
| Across the month end | `current_streak(['2026-11-30', '2026-12-01'], '2026-12-01')` | `2` |
| A gap breaks the streak | `current_streak(['2026-12-01', '2026-12-02', '2026-12-04', '2026-12-05'], '2026-12-05')` | `2` |
| Longest streak in the middle | `longest_streak(['2026-12-01', '2026-12-03', '2026-12-04', '2026-12-05', '2026-12-07'])` | `3` |
| Days in any order | `current_streak(['2026-12-07', '2026-12-05', '2026-12-06'], '2026-12-07')` | `3` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Nothing done | `current_streak([], '2026-12-07')` | `0` |
| Only yesterday | `current_streak(['2026-12-06'], '2026-12-07')` | `1` |
| Across the new year | `current_streak(['2026-12-30', '2026-12-31', '2027-01-01'], '2027-01-01')` | `3` |
| Duplicates count once | `current_streak(['2026-12-07', '2026-12-07', '2026-12-06'], '2026-12-07')` | `2` |
| A streak that ended two days ago | `current_streak(['2026-12-03', '2026-12-04', '2026-12-05'], '2026-12-07')` | `0` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Today isn't a date | `current_streak(['2026-12-07'], 'today')` | raises `ValueError` |
| A bad date in the list | `longest_streak(['2026-12-07', '2026-13-01'])` | raises `ValueError` |
