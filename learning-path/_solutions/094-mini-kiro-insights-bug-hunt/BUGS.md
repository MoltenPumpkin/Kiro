# Bugs in 094 mini-Kiro Insights Bug Hunt

There were **4** bugs: two in the API, two in the page.

## Bug 1: a count's year adds up every metric

- **Where:** `store.py`, `year()`, the count query:
  `SELECT date, SUM(value) FROM entries WHERE date >= ? AND date < ? GROUP BY date`.
- **What happened:** the `WHERE` had no `metric = ?`, so `SUM` added up
  *every* metric's entries on each day. Water on 1 March showed 4005
  because Steps had 4000 that day. With only one metric it looked fine,
  which is why it got past a quick try in the browser.
- **Fix:** `WHERE metric = ? AND date >= ? AND date < ?`, with `name` as
  the first parameter (the number query already had it).
- **Cases that show it:** "A count's year".

## Bug 2: 31 December is never in the year

- **Where:** `store.py`, `year()`: `end = f"{year:04d}-12-31"` used with
  `date < ?`.
- **What happened:** `<` stops *before* the end, so the last day of every
  year was left out. A half-open range needs the day *after* the last
  one as its end.
- **Fix:** `end = f"{year + 1:04d}-01-01"` (keep `date < ?`).
- **Cases that show it:** "The edges of the year".

## Bug 3: `toISOString()` gives the UTC day, not the local one

- **Where:** `src/quilt.js`, `isoDate()`: `date.toISOString().slice(0, 10)`.
- **What happened:** `new Date(2026, 0, 1)` is midnight *local* time. In
  New Zealand that's 11:00 on 31 December in UTC, and `toISOString()`
  always speaks UTC, so every square was named after the day before:
  the year started on `2025-12-31`, and clicking 1 March opened
  28 February. In London (and in UTC test runs) nothing looked wrong.
- **Fix:** build the text from local parts:
  `` `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}` ``
  (the unused `pad` was the clue).
- **Cases that show it:** "Seen from New Zealand".

## Bug 4: small values look like nothing

- **Where:** `src/heat.js`, `heatLevel()`: `Math.min(4, Math.floor((4 * value) / top))`.
- **What happened:** `Math.floor` rounds down, so anything under a
  quarter of the top came out as level 0, the same colour as a day with
  nothing logged, and every other day was a level too low.
- **Fix:** `Math.min(4, Math.max(1, Math.ceil((4 * value) / top)))`:
  round up, and never below 1 for a logged day.
- **Cases that show it:** "Heat levels", "Seen from New Zealand".
