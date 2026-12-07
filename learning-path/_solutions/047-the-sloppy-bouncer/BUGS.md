# Bugs in 047 The Sloppy Bouncer

There were **3** bugs, one in each `clean_` function.

## Bug 1: `clean_name` checks for emptiness before stripping

- **Where:** `bouncer.py`, `clean_name`: `if not isinstance(raw, str) or
  not raw:` runs on the *raw* text, then `name = raw.strip()`.
- **What happened:** `"   "` isn't empty, so it passed the check, and was
  then stripped to `""`, a guest with no name.
- **Fix:** strip first, then check the cleaned name: `if not 1 <= len(name)
  <= 30: raise ValueError(...)`.
- **Cases that show it:** "Only spaces", "Admitting a blank name".

## Bug 2: `clean_date` only checks the shape

- **Where:** `bouncer.py`, `clean_date`: only `DATE_PATTERN` is checked.
- **What happened:** anything shaped like a date got in: `2026-02-30`,
  `2026-13-01`, `2025-02-29` (not a leap year).
- **Fix:** after the pattern, `datetime.date.fromisoformat(raw)` inside
  `try`, raising the same `ValueError` if it fails.
- **Cases that show it:** "Impossible dates", "Not a leap year".

## Bug 3: a typo in `COLOR_PATTERN`'s character class

- **Where:** `bouncer.py`, `COLOR_PATTERN = re.compile(r"^#[0-9a-fA-f]{6}$")`.
- **What happened:** `A-f` was meant to be `A-F`. As a range, `A-f` covers
  every capital letter, then ``[ \ ] ^ _ ` `` and then `a` to `f`, so
  `#GGGGGG`, `#ZZZZZZ` and `#[]^_^]` all passed.
- **Fix:** `[0-9a-fA-F]`.
- **Cases that show it:** "Letters past F", "Punctuation", "Admitting a
  bad wristband".
