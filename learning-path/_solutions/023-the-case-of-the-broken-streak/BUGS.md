# Bugs in 023 The Case of the Broken Streak

There were **2** bugs, both in `current_streak` in `streaks.py`.

## Bug 1: the streak is 0 until today is done

- **Where:** the grace rule at the top: `if day.isoformat() not in done:
  return 0`.
- **What happened:** every morning, before you'd logged anything, your
  streak showed 0, even if you'd met the goal every day until yesterday.
- **Fix:** step back to yesterday instead of giving up:
  `day -= timedelta(days=1)`. If yesterday isn't done either, the loop below
  simply counts 0.
- **Cases that show it:** "Today isn't done yet", "Only yesterday".

## Bug 2: stepping back a day breaks at month ends

- **Where:** inside the `while` loop: `day = day.replace(day=day.day - 1)`.
- **What happened:** `replace` only changes the day number. On the 1st of
  a month it asks for day 0, which raises `ValueError: day is out of range
  for month`.
- **Fix:** `day -= timedelta(days=1)`, which handles month and year ends.
- **Cases that show it:** "Across the month end", "Across the new year".
