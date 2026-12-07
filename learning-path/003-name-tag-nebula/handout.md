# 003 · Name Tag Nebula

**Unit 1: First steps in Python** · Assignment 3 of 100 · Type: **Build** · Time: about 25 minutes

## Mission

Welcome aboard Nebula Station! Every crew member needs a glowing badge, and
the badge printer only understands neatly lined-up text. Turn messy crew data
like `"  ada lovelace "` into a crisp badge.

```text
+------------------------------+
| NEBULA STATION CREW BADGE    |
| Name:   ADA LOVELACE         |
| Role:   Navigator            |
| ID:     #0042                |
| Oxygen: 87.5%                |
| Call sign: ADA-42            |
+------------------------------+
```

## What you'll learn

- **String methods**: `.strip()`, `.upper()`, `.title()`.
- **Slicing**: taking part of a string with `[:3]`.
- **f-strings**: putting values into text, with widths and number formats.

## Why it matters

Kiro shows numbers to people all day: `2.5 km`, `87%`, `08:30`. Its terminal
tool `app.py` lines up columns with the same f-string tricks
(`f"{name:<20}"`), and its server prints messages like
`f"Kiro is running at http://{host}:{port}"` (in `server.py`).

## The concept

A **string** is text. A **method** is an action a value can do, written
with a dot after it:

| Code | Result |
|------|--------|
| `"  hi there ".strip()` | `"hi there"` (spaces removed from both ends) |
| `"hi there".upper()` | `"HI THERE"` |
| `"hi there".title()` | `"Hi There"` |
| `"rocket"[:3]` | `"roc"` (the first 3 characters: a **slice**) |
| `"ab" * 3` | `"ababab"` |
| `"ab" + "cd"` | `"abcd"` (joining strings is called **concatenation**) |
| `str(42)` | `"42"` (turns a number into a string) |

An **f-string** has an `f` before the quote. Anything in `{curly braces}` is
worked out and put into the text. After a colon you can say how to format
it:

```python
planet = "mars"
moons = 2
gravity = 0.379
print(f"{planet.title()} has {moons} moons")    # Mars has 2 moons
print(f"[{planet:<8}]")                          # [mars    ]  (left-aligned, 8 wide)
print(f"#{moons:03d}")                           # #002     (3 digits, zeros in front)
print(f"{gravity:.1%}")                          # 37.9%    (a percentage, 1 decimal)
```

`:<8` pads with spaces to a width of 8, `:03d` pads a whole number with
zeros, and `:.1%` multiplies by 100 and adds a `%` sign.

If you give a format the wrong kind of value, like `:d` with the string
`"42"`, Python crashes with a **ValueError**.

## Your tasks

Open `starter/badge.py`. The crew data is at the top; the `print` lines at
the bottom are done. Build each line's text (without the `|` borders and
padding; the prints add those):

1. `name_line`: `Name:   ` (with 3 spaces) then the name with spaces
   stripped, in capitals, cut to at most 20 characters.
2. `role_line`: `Role:   ` then the role, stripped, in Title Case.
3. `id_line`: `ID:     #` then the ID padded to 4 digits with zeros.
4. `oxygen_line`: `Oxygen: ` then the oxygen level as a percentage with 1
   decimal place.
5. `call_sign_line`: `Call sign: ` then the first 3 letters of the cleaned
   name, a dash, and the ID (not padded), like `ADA-42`.

## Done when

All 10 cases in `examples/EXAMPLES.md` pass. Three of them:

| Input at the top | The line that changes (inside its borders) |
|------------------|-----------------------|
| `name = "  ada lovelace "`, `crew_id = 42` | `Name:   ADA LOVELACE` |
| `oxygen = 1.0` | `Oxygen: 100.0%` |
| `crew_id = "42"` (a string!) | crashes with `ValueError` before printing anything |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Give badges a **rank stripe**: a line of `*` whose length is
`len(role.strip())`. (`len` counts the characters in a string.)

## Reflect

- Why do the prints use `:<28`, and what happens when the name is longer
  than 28 characters? (That's why TODO 1 cuts it to 20.)
- `"42"` and `42` look the same when printed. How are they different to
  Python?

## Hints

<details><summary>Hint 1</summary>

Methods can be chained: `name.strip().upper()` strips first, then capitalizes
the result.

</details>

<details><summary>Hint 2</summary>

Store the cleaned name in its own variable (say `clean_name`) first. Then
`clean_name[:20]` and `clean_name[:3]` are easy.

</details>

<details><summary>Hint 3</summary>

`id_line = f"ID:     #{crew_id:04d}"` pads to 4 digits. The oxygen line
uses `{oxygen:.1%}` the same way.

</details>
