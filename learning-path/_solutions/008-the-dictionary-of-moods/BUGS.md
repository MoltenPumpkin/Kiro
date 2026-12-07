# Bugs in 008 The Dictionary of Moods

There was **1** bug.

## Bug 1: the weekly count never goes above 1

- **Where:** `moods.py`, the counting loop (`for m in week:`), the line
  `counts[m] = 1`.
- **What happened:** every time a mood was seen, its count was *set* to 1
  instead of *increased* by 1, so each mood showed `1` and "Most common" was
  always the first mood of the week.
- **Fix:** `counts[m] = counts.get(m, 0) + 1`. `.get(m, 0)` gives the count
  so far, or 0 the first time a mood appears.
- **Cases that show it:** every case whose week has a repeated mood, such as
  "Happy, three times this week".
