# Examples: 028 The Date That Wasn't

Each case calls `parse_date(text)` from `dates.py`.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Already ISO | `parse_date('2026-12-07')` | `'2026-12-07'` |
| Day-first slashes | `parse_date('03/04/2026')` | `'2026-04-03'` |
| Christmas with slashes | `parse_date('25/12/2026')` | `'2026-12-25'` |
| Dots | `parse_date('07.12.2026')` | `'2026-12-07'` |
| Month name first | `parse_date('Dec 7, 2026')` | `'2026-12-07'` |
| Day, month name, year | `parse_date('7 Dec 2026')` | `'2026-12-07'` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Just after midnight, one hour ahead of UTC | `parse_date('2026-12-07T00:30:00+01:00')` | `'2026-12-07'` |
| Late evening, behind UTC | `parse_date('2026-12-07T23:30:00-05:00')` | `'2026-12-07'` |
| A UTC timestamp with Z | `parse_date('2026-12-07T10:00:00Z')` | `'2026-12-07'` |
| Spaces around | `parse_date('  2026/12/07 ')` | `'2026-12-07'` |
| Leap day | `parse_date('29/02/2024')` | `'2024-02-29'` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| The 31st of February | `parse_date('31/02/2026')` | raises `ValueError` |
| Words | `parse_date('next tuesday')` | raises `ValueError` |
| Empty text | `parse_date('')` | raises `ValueError` |
