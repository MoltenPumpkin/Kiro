# Bugs in 028 The Date That Wasn't

There were **2** bugs in `dates.py`.

## Bug 1: slashes were read month first

- **Where:** the `FORMATS` list, the second entry `"%m/%d/%Y"`.
- **What happened:** `03/04/2026` was read as March 4 instead of 3 April,
  silently. Dates with a day above 12, like `25/12/2026`, didn't fit at all
  and raised `ValueError`.
- **Fix:** `"%d/%m/%Y"`, as the comment above the list promises.
- **Cases that show it:** "Day-first slashes", "Christmas with slashes".

## Bug 2: timestamps were moved to UTC

- **Where:** the timestamp branch:
  `stamp.astimezone(timezone.utc).date()`.
- **What happened:** converting to UTC moves late-night and early-morning
  times across midnight. `2026-12-07T00:30:00+01:00` became the 6th.
- **Fix:** `return stamp.date().isoformat()`: the date as written.
- **Cases that show it:** "Just after midnight, one hour ahead of UTC",
  "Late evening, behind UTC".
