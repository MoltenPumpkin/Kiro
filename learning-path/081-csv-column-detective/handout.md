# 081 · CSV Column Detective

**Unit 9: Imports, integrations and running for real** · Assignment 81 of 100 · Type: **Build** · Time: about 75 minutes

## Mission

Someone hands you a spreadsheet export with no instructions. Which column
is the date? Which one holds the numbers? Is it even split by commas, or
by semicolons, like European Excel does? And did Strava or Garmin write
it? Build a detective that reads a CSV file and works all of that out on
its own, so an import page can make good guesses before you've clicked
anything.

## What you'll learn

- Sniffing a file's **delimiter** and stripping Excel's byte-order mark.
- Recognising a known app's export from its header row.
- Guessing columns from their **names** first, and their **contents**
  second ("80% of these cells look like dates").

## Why it matters

Kiro's import page does exactly this. `preview_csv()` in
`backend/importers.py` spots Strava and Garmin exports by their header
names, and `guess_columns()` picks the date, time, value and notes columns
of any other spreadsheet: first by words in the header, then by whether
most of a column's first 20 cells can be read. `decode()` strips the
byte-order mark Excel likes to add. Your detective is a small version of
that.

## The concept

**Delimiters.** "CSV" files from different countries split cells with
`,`, `;` or a tab. The first line usually tells you which: count each
candidate and take the most common.

```python
line = "Name;Score;Note"
{d: line.count(d) for d in [",", ";", "\t"]}     # {',': 0, ';': 2, '\t': 0}
```

Then hand it to the `csv` module, which deals with quotes for you:
`csv.reader(io.StringIO(text), delimiter=";")`.

**The byte-order mark.** Excel often starts a UTF-8 file with the
invisible character `"﻿"`. If you don't remove it, your first header
is `"﻿Date"`, not `"Date"`, and nothing matches.

**Guessing by name, then by content.** Header words are the strongest
clue. When there's none, look at the cells: a column where at least 80%
of the non-empty cells in the first 20 rows look like numbers is probably
the value column. A worked example on a different job, finding a "yes/no"
column:

```python
def yes_no_column(header, rows):
    sample = rows[:20]
    for index in range(len(header)):
        cells = [row[index].strip() for row in sample if index < len(row) and row[index].strip()]
        if cells and sum(cell.lower() in ("yes", "no") for cell in cells) >= 0.8 * len(cells):
            return index
    return None
```

## Your tasks

In `starter/detective.py` (`decode`, `describe` and `main` are given):

1. `pick_delimiter(first_line)`: `","`, `";"` or `"\t"`, whichever appears
   most in the line; `","` if none appears or there's a tie.
2. `read_table(text)`: remove a leading `"﻿"`, read the text with the
   delimiter of its first line, drop rows whose cells are all blank, and
   strip the header cells. Return `[header, rows]`. Fewer than 2 rows
   left: `ValueError("This CSV has no rows of data.")`.
3. `looks_like_date(text)` and `looks_like_number(text)` (see their
   docstrings for exactly what counts).
4. `guess_source(header)`: `"strava"` if the header has `Activity ID`,
   `Activity Date` and `Activity Type`; `"garmin"` if it has
   `Activity Type`, `Date` and `Title`; otherwise `"table"`.
5. `guess_columns(header, rows)`: `{"date": i, "value": i, "notes": i}`
   (indexes, or `None`), following the rules in its docstring.

Then try it: `python3 detective.py water.csv`.

## Done when

All 16 cases in `examples/EXAMPLES.md` pass. Three of them:

| Call | Result |
|------|--------|
| `pick_delimiter("Day;Glasses;Comment")` | `";"` |
| `looks_like_date("12/7/2026")` | `True` |
| `guess_columns(["A", "B", "C"], ...)` with dates in A and numbers in C | `{"date": 0, "value": 2, "notes": None}` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Also guess a **time** column (`07:30`, `7:30 pm`), but never the same
column as the date.

## Reflect

- When would the 80% rule guess wrong? What would you show the user so
  they can fix the guess?
- Why look at only the first 20 rows?

## Hints

<details><summary>Hint 1</summary>

`max([",", ";", "\t"], key=line.count)` picks the most common, and on a
tie keeps the first one it saw, which is `","`.

</details>

<details><summary>Hint 2</summary>

For dates, try the patterns with `re.fullmatch`, then let
`datetime.date(year, month, day)` decide whether the date is real (it
raises `ValueError` for 30 February).

</details>

<details><summary>Hint 3</summary>

Write one helper, `mostly(index, test)`, that answers "do at least 80% of
the non-empty cells in this column's first 20 rows pass `test`?" and use
it for both the date and the value.

</details>
