# 047 · The Sloppy Bouncer

**Unit 5: The web backend** · Assignment 47 of 100 · Type: **Debug** (3 bugs) · Time: about 55 minutes

## Mission

The Moonlight Club's guest list API has a bouncer: three little functions
that check each guest's name, birthday and wristband colour before letting
them in. But the bouncer is sloppy. A guest called "   " got in. So did one
born on the 30th of February, and one with a wristband coloured `#GGGGGG`.
Find the **3** bugs and send those guests home.

## What you'll learn

- **Validation** (refusing bad input) and **cleaning** (tidying good input).
- Why a regular expression that *looks* right can still let things through.
- Checking that a date is real with `datetime.date.fromisoformat`.
- Testing the edges: blank, too long, almost right.

## Why it matters

Everything that reaches Kiro's database goes through the `clean_*`
functions near the top of `backend/api.py`: `clean_name`, `clean_date`,
`clean_color` and friends. They strip, lowercase and check, and raise
`ValueError` (a `400`) for anything else. Kiro's `clean_date` checks the
*shape* of a date; you'll go one step further and check that the date
exists.

## The concept

**Validate, then clean.** Every value from outside (a request, a file, a
form) is untrusted until checked. A good checker:

1. Checks the **type** first (a name must be a `str`, not `None` or `5`).
2. **Cleans**: strip spaces, lowercase where it doesn't matter.
3. Validates the **cleaned** value, so `"   "` becomes `""` and fails.
4. Returns the cleaned value, or raises `ValueError` saying what's expected.

**Character classes need care.** `[a-z]` is a *range*: every character from
`a` to `z` in the character table. Ranges are easy to get subtly wrong:
in the table, the capitals come first, then `[ \ ] ^ _ `` ` ``, then the
small letters. Test the characters just outside what you meant!

```python
re.fullmatch(r"[0-9A-F]{4}", "BEEF")     # match
re.fullmatch(r"[0-9A-F]{4}", "beef")     # None: small letters aren't in it
```

**A date-shaped string isn't always a date.** `\d{4}-\d{2}-\d{2}` happily
accepts `2026-02-30` and `2026-13-01`. Let Python decide:

```python
import datetime
datetime.date.fromisoformat("2024-02-29")   # fine: 2024 is a leap year
datetime.date.fromisoformat("2026-02-29")   # ValueError: day is out of range
```

## Your tasks

1. Run the checks. Most failing cases call the three `clean_*` functions
   in `starter/bouncer.py` directly.
2. Find and fix the bug in each of `clean_name`, `clean_date` and
   `clean_color`. Read each docstring carefully: it's the rule.
3. Don't change the error messages.

## Done when

All 14 cases in `examples/EXAMPLES.md` pass. Three of them:

| Call | Result |
|------|--------|
| `clean_name("   ")` | raises `ValueError` |
| `clean_date("2026-02-30")` | raises `ValueError` |
| `clean_color("#GGGGGG")` | raises `ValueError` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add `clean_age(raw)`: a whole number from 18 to 120 (but not `True`!), and
use it in `POST /api/guests`.

## Reflect

- Which bug was hardest to *see* in the code? Why?
- The `$` in a regular expression also matches just before a final newline
  (`"#ffffff\n"`). Which function in Python avoids that?

## Hints

<details><summary>Hint 1</summary>

`clean_name`: what does `not raw` say about `"   "`? Strip first, then
check.

</details>

<details><summary>Hint 2</summary>

`clean_date`: after the pattern check, call
`datetime.date.fromisoformat(raw)` inside `try`, and raise the same
`ValueError` message if it fails.

</details>

<details><summary>Hint 3</summary>

`clean_color`: look very closely at the character class. Which range is a
typo? (It should cover `A` to `F`.)

</details>
