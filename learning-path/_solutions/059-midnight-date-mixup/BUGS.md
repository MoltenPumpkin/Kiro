# Bugs in 059 Midnight Date Mixup

There were **3** bugs, all in `diary.js`. They only show outside UTC, which
is why "it works for me" in London in winter.

## Bug 1: `dayKey` uses UTC

- **Where:** `dayKey`: `new Date(when).toISOString().slice(0, 10)`.
- **What happened:** `toISOString()` always shows UTC. 11:30 pm on
  7 December in Los Angeles is 7:30 am on 8 December in UTC, so late
  entries were filed under the next day (and early-morning ones in Tokyo
  under the day before).
- **Fix:** build the text from the local parts: `getFullYear()`,
  `getMonth() + 1` and `getDate()`, padded to two digits.
- **Cases that show it:** "A late entry in Los Angeles", "An early entry in
  Tokyo", "Grouping a night's entries".

## Bug 2: `parseDay` reads date-only text as UTC

- **Where:** `parseDay`: `new Date(text)`.
- **What happened:** JavaScript reads `"2026-12-07"` as midnight **UTC**,
  which is 4 pm on 6 December in Los Angeles, so weekdays (and months, on
  the 1st) came out a day early west of London.
- **Fix:** split the text and build a local date:
  `new Date(year, month - 1, day)`.
- **Cases that show it:** "Monday in Los Angeles", "The first of the month
  in Los Angeles".

## Bug 3: `monthLabel` adds 1 to a 0-based month

- **Where:** `monthLabel`: `MONTHS[date.getMonth() + 1]`.
- **What happened:** `getMonth()` already counts from 0, and so does the
  `MONTHS` array. Adding 1 gave the next month's name, and `undefined` for
  December.
- **Fix:** `MONTHS[date.getMonth()]`. (The `+ 1` is only right when
  *writing* a month number, as in `dayKey`.)
- **Cases that show it:** "December in Tokyo", "In UTC too".

Note: bugs 1 and 2 cancel each other out in `addDays` (both work in UTC),
which hid them. Fixing only one of them breaks `addDays`; fixing both makes
everything right.
