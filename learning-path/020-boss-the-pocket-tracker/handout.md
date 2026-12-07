# 020 · BOSS: The Pocket Tracker

**Unit 2: Programs that remember** · Assignment 20 of 100 · Type: **Build** (boss level) · Time: about 60 minutes

## Mission

Build a real, pocket-sized habit tracker for the terminal. It remembers
everything in a JSON file, logs values for any day, shows the last few days
as a table, and exports a report. This is a mini version of Kiro's own
command-line tool, `app.py`.

```text
$ python3 tracker.py log water 1.5 --date 2026-12-06
Logged 1.5 water on 2026-12-06 (day total: 1.5).
$ python3 tracker.py show --days 3 --today 2026-12-07
water
  2026-12-05  -
  2026-12-06  1.5
  2026-12-07  -
  total 1.5, best 1.5 on 2026-12-06
```

## What you'll learn

No single new idea: this boss combines **loops** (11), **modules and
`main`** (12), **exceptions** (13), **files** (14), **comprehensions** (15),
**sorting** (16), **dates** (17), **JSON** (18) and **argparse** (19).
The new skill is **designing data**: choosing how to store entries so that
every command is easy.

## Why it matters

Kiro's `app.py` does this exact job: `log`, `show` and `export` commands
over your saved entries. The way you'll store entries, a list of small
dictionaries with a metric, a date and a value, is the same shape as a row
in Kiro's `entries` database table.

## The concept

**Designing data** means deciding how information is stored before writing
the code that uses it. A good shape makes every command short. Here, the
file holds one list of entries:

```json
{
  "entries": [
    {"metric": "water", "date": "2026-12-06", "value": 1.5},
    {"metric": "water", "date": "2026-12-06", "value": 0.5}
  ]
}
```

Several entries may share a day; a day's value is their **total**. From this
one list you can answer everything with a loop or comprehension: the
metrics (a `set` of names; a **set** is a collection without duplicates,
written `set(...)`), a metric's totals per day, or the entries to remove
for `--set`.

A small helper keeps numbers tidy: `f"{2.0:g}"` gives `2` and `f"{1.5:g}"`
gives `1.5` (`:g` drops a pointless `.0`).

Testing tip: the commands take `--date` and `--today` options, so the
checks never depend on what day it is when they run.

## Your tasks

Fill in `starter/tracker.py`. Every function's docstring gives the exact
behavior and messages. In order:

1. `load` / `save`: read and write `tracker.json` (`{"entries": [...]}`, saved
   with `indent=2` and a newline at the end). A missing file means no
   entries.
2. `parse_day(text)`: an ISO date, or exit with
   `error: dates look like 2026-12-07`.
3. `day_totals(entries, metric)`: `{date: total}` in date order.
4. `report(entries, metrics, today, days)`: the lines of the table.
5. `build_parser` and the three commands, `log`, `show` and `export`.

## Done when

All 14 cases in `examples/EXAMPLES.md` pass, and they check `tracker.json`
too. Three of them:

| Command | Result |
|---------|--------|
| `log water 2 --date 2026-12-07` (water 1.5 already that day) | `Logged 2 water on 2026-12-07 (day total: 3.5).` |
| `log water 1 --date 2026-12-07 --set` | `Set water to 1 on 2026-12-07.` (that day's other water entries removed) |
| `log water 2 --date 07/12/2026` | exit code 1; `error: dates look like 2026-12-07` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add `tracker.py undo`, which removes the most recently logged entry and says
what it removed.

## Reflect

- Kiro stores entries in a database table instead of a JSON file. What
  problems would a JSON file run into with ten years of data?
- Which command was easiest because of how the data is shaped?

## Hints

<details><summary>Hint 1</summary>

`day_totals`: loop over the entries of that metric, adding into a dict with
`totals[e["date"]] = totals.get(e["date"], 0) + e["value"]`; then return
`{d: totals[d] for d in sorted(totals)}`.

</details>

<details><summary>Hint 2</summary>

`report`: for each metric, loop `i` from `days - 1` down to `0` and use
`today - timedelta(days=i)` to list the dates oldest first. Collect the
values found to work out the total and best.

</details>

<details><summary>Hint 3</summary>

For `--set`, rebuild the list without that metric's entries on that day:
`[e for e in entries if not (e["metric"] == metric and e["date"] == day)]`.
`export` writes `"\n".join(lines) + "\n"` to the file.

</details>
