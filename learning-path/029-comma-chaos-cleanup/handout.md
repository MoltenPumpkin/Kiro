# 029 · Comma Chaos Cleanup

**Unit 3: The brain: logic and tests** · Assignment 29 of 100 · Type: **Refactor** · Time: about 40 minutes

## Mission

The Chess Club's roster program cleans up their member list: it tidies
names and emails, drops blank rows, sorts the members and writes a fresh
CSV file. It works, even for names like `"Smith, Jr."`, but only thanks to
60 lines of hand-made comma-and-quote juggling. Replace all of it with
Python's `csv` module, and keep every output byte-for-byte the same.

## What you'll learn

- **CSV** files: rows of comma-separated values, and **quoting**.
- `csv.DictReader` and `csv.writer`.
- Opening CSV files with `newline=""`.
- Why you should use a well-tested library instead of hand-made parsing.

## Why it matters

Kiro's importer reads CSV exports from many apps (`backend/importers.py`),
and its Export button writes CSV files. Real CSV files have commas inside
quoted values, doubled quotes and line breaks in cells. The `csv` module
handles all of it, which is why Kiro uses it rather than `line.split(",")`.

## The concept

A **CSV file** (comma-separated values) is a table as plain text. The first
row is usually the **header** with the column names:

```text
name,email,joined
"Smith, Jr.",jr@example.com,2024-05-01
"Ada ""Countess"" Lovelace",ada@example.com,2023-01-15
```

A value containing a comma or a quote is wrapped in quotes (**quoting**),
and a quote inside is doubled (`""`). That's why `split(",")` breaks.

```python
import csv

with open("members.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):         # each row is a dict by column name
        print(row["name"], row["email"])

with open("out.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file, lineterminator="\n")
    writer.writerow(["name", "email"])
    writer.writerow(["Smith, Jr.", "jr@example.com"])   # quoted for you
```

`newline=""` lets the `csv` module handle line endings itself. Always use
it for CSV files. `lineterminator="\n"` writes plain `\n` line ends instead
of the default `\r\n`. `DictReader.fieldnames` holds the header's column
names. `DictReader` skips completely empty lines.

## Your tasks

1. Run the checks on `starter/roster.py`: they pass.
2. Replace `parse_csv` and `to_csv_line` with the `csv` module: read with
   `csv.DictReader`, write with `csv.writer`. Delete the hand-made code.
3. Keep every message and the output file identical. Run the checks after
   each step. Tick `tests/CHECKLIST.md`.

## Done when

The checks still pass (all 11 cases), for example:

| members.csv contains | cleaned.csv gets |
|----------------------|------------------|
| `"  smith, jr. ",JR@Example.com,2024-05-01` | `"Smith, Jr.",jr@example.com,2024-05-01` |
| a row with an empty name | (skipped; the message says `skipped 1`) |
| no `name` column | exit code 1, `members.csv needs a name column` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a `--sort joined` option (with `argparse`, from assignment 19) to sort
by join date instead of name.

## Reflect

- How many lines did you delete? How sure are you that the hand-made parser
  handled every case the `csv` module does?
- What does "byte-for-byte the same" protect, in a refactor?

## Hints

<details><summary>Hint 1</summary>

Reading: `reader = csv.DictReader(file)`; check
`"name" in (reader.fieldnames or [])`; then loop over `reader`.

</details>

<details><summary>Hint 2</summary>

Writing: `writer = csv.writer(file, lineterminator="\n")`, then
`writer.writerow(FIELDS)` and one `writer.writerow([...])` per member.

</details>

<details><summary>Hint 3</summary>

Use `row.get("email") or ""` for a missing value: `DictReader` gives `None`
for a column that's missing from a short row.

</details>
