# Examples: 059 Midnight Date Mixup

Each case calls a function from your `diary.js` with the computer's time zone set to `tz` first: America/Los_Angeles (UTC-8 in winter), Asia/Tokyo (UTC+9) or UTC.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A late entry in Los Angeles | `dayKey("2026-12-07T23:30:00-08:00")` | `"2026-12-07"` |
| An early entry in Tokyo | `dayKey("2026-12-07T06:15:00+09:00")` | `"2026-12-07"` |
| Monday in Los Angeles | `weekdayName("2026-12-07")` | `"Monday"` |
| December in Tokyo | `monthLabel("2026-12-07")` | `"December 2026"` |
| Grouping a night's entries | `byDay([{"at": "2026-12-07T21:00:00-08:00", "text": "Owl spotted"}, {"at": "2026-12-07T23:30:00-08:00", "text": "Second owl"}, {"at": "2026-12-08T00:10:00-08:00", "text": "Bedtime"}])` | `{"2026-12-07": ["Owl spotted", "Second owl"], "2026-12-08": ["Bedtime"]}` |
| Adding days | `addDays("2026-12-30", 3)` | `"2027-01-02"` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| In UTC too | `monthLabel("2026-01-15")` | `"January 2026"` |
| The first of the month in Los Angeles | `monthLabel("2026-03-01")` | `"March 2026"` |
| Going back across a year | `addDays("2026-01-02", -5)` | `"2025-12-28"` |
| A late entry in UTC | `dayKey("2026-12-07T23:30:00Z")` | `"2026-12-07"` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Text that isn't a moment | `dayKey("sometime")` | raises `RangeError` |
| No entries | `byDay([])` | `{}` |
