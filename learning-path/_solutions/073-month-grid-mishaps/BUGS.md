# Bugs in 073 Month Grid Mishaps

There were **3** bugs, all in `src/components/MonthGrid.vue`.

## Bug 1: the next month's first day

- **Where:** `const first = new Date(props.year, props.month, 1);`.
- **What happened:** the `month` prop is 1 to 12, but `new Date` counts
  months from 0. So December (12) made 1 January of the next year, and the
  blank boxes followed the wrong month's first weekday. No error: month
  index 12 just rolls over.
- **Fix:** `new Date(props.year, props.month - 1, 1)`. (The month's length,
  `new Date(year, month, 0)`, was right: day 0 of the next month index is
  the last day of this month.)
- **Cases that show it:** "December 2026", "February 2026", "A leap
  February".

## Bug 2: blanks that ignore the week start

- **Where:** `const blanks = first.getDay();`.
- **What happened:** the headings were rotated by `weekStart`, but the
  number of blank boxes always assumed Sunday-first weeks, so with Monday
  first every day sat under the wrong heading.
- **Fix:** `const blanks = (first.getDay() - props.weekStart + 7) % 7;`.
- **Cases that show it:** "Weeks from Monday", "A month starting on Sunday,
  from Monday".

## Bug 3: zero shown as nothing

- **Where:** `:class="{ 'has-value': cell.value }"` and
  `{{ cell.value || "" }}`.
- **What happened:** 0 is falsy, so a day with 0 logged looked exactly like
  a day with nothing logged.
- **Fix:** `:class="{ 'has-value': cell.value !== null }"` and
  `{{ cell.value ?? "" }}`.
- **Cases that show it:** "A zero", "Values in the boxes".
