# 027 · Regex Rodeo

**Unit 3: The brain: logic and tests** · Assignment 27 of 100 · Type: **Build** · Time: about 45 minutes

## Mission

Yee-haw! A herd of strings is stampeding through town: names, dates, colors,
clock times, numbers hiding in sentences. Your lasso is the **regular
expression**. Rope in the valid ones, clean them up, and let the rest gallop
away.

## What you'll learn

- **Regular expressions** (regex): patterns that describe text.
- `re.fullmatch`, `re.findall`, and **groups** with `( )`.
- Character classes `[a-z]`, `\d`, `\s`; counts `{2}`, `{1,2}`, `?`, `*`,
  `+`; alternatives `(am|pm)`.

## Why it matters

Kiro checks text from the outside world before trusting it. The API makes
sure a color looks like `#a1b2c3` and a date like `2026-12-07`
(`backend/api.py`). The importers spot dates and numbers in CSV files from
other apps (`backend/importers.py`). Regexes do that checking in one line
each.

## The concept

A **regular expression** is a tiny language for describing text patterns.
Python's `re` module runs them. Write patterns as **raw strings** (`r"..."`)
so backslashes stay as they are.

| Pattern | Matches |
|---------|---------|
| `cat` | exactly `cat` |
| `[aeiou]` | one vowel (a **character class**) |
| `[a-z0-9]` | one lowercase letter or digit |
| `\d` / `\s` | one digit / one space-like character |
| `x?` / `x*` / `x+` | `x` zero or one / any number / one or more times |
| `\d{4}` / `\d{1,2}` | exactly 4 digits / 1 or 2 digits |
| `(am\|pm)` | `am` or `pm` |
| `\.` | a real dot (plain `.` means "any character") |

```python
import re

re.fullmatch(r"[A-Z]{2}\d{3}", "AB123")      # a match object (truthy)
re.fullmatch(r"[A-Z]{2}\d{3}", "AB1234")     # None: fullmatch needs ALL the text to fit

m = re.fullmatch(r"(\d+)x(\d+)", "1920x1080")
m.group(1), m.group(2)                       # ('1920', '1080'): the bracketed groups

re.findall(r"\d+", "3 cats and 12 dogs")     # ['3', '12']: every match
```

`re.fullmatch` returns `None` when the text doesn't fit, so `if m:` checks
for a match. `flags=re.IGNORECASE` makes letters match either case.

## Your tasks

Fill in the five functions in `starter/rodeo.py`:

1. `is_metric_name(text)`: starts with a lowercase letter; then up to 29
   more lowercase letters, digits, spaces, `_` or `-`.
2. `looks_like_date(text)`: the shape `YYYY-MM-DD` (digits only; it doesn't
   check the date is real).
3. `parse_color(text)`: six hex digits, with or without `#`, any case,
   spaces around allowed. Returns `"#a1b2c3"` (lowercase), or `None`.
4. `parse_time(text)`: `8:05`, `08:05`, `8.05`, `8:05pm`, `12:30 am` →
   `"HH:MM"` in 24-hour time, or `None` for an impossible time.
5. `find_numbers(text)`: every number in a sentence, as floats, including
   negatives and decimals.

## Done when

All 18 cases in `examples/EXAMPLES.md` pass. Three of them:

| Call | Result |
|------|--------|
| `parse_color("A1B2C3")` | `'#a1b2c3'` |
| `parse_time("8:05pm")` | `'20:05'` |
| `find_numbers("Ran 5.2 km, then -3 degrees")` | `[5.2, -3.0]` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Accept 3-digit shorthand colors too: `#abc` means `#aabbcc`.

## Reflect

- Why does `parse_time` still need ordinary `if` checks after the regex
  matches?
- When is a regex the wrong tool? (Think about checking a date is real.)

## Hints

<details><summary>Hint 1</summary>

Metric names: `r"[a-z][a-z0-9 _-]{0,29}"`. Inside `[...]`, put `-` last so
it means a real dash, not a range.

</details>

<details><summary>Hint 2</summary>

Colors: `re.fullmatch(r"#?([0-9a-fA-F]{6})", text.strip())`, then
`"#" + m.group(1).lower()`.

</details>

<details><summary>Hint 3</summary>

Times: `r"(\d{1,2})[:.](\d{2})\s*(am|pm)?"` on `text.strip().lower()`.
Group 3 is `None` without am/pm. With am/pm the hour must be 1–12; `12am`
is hour 0, and `pm` adds 12 (except `12pm`). Then check hour < 24 and
minute < 60.

</details>
