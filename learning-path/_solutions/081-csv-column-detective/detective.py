"""
detective.py: work out what's inside a CSV file.

    python3 detective.py export.csv
"""

import csv
import datetime
import io
import re
import sys

DATE_WORDS = ("date", "day", "timestamp", "when")
VALUE_WORDS = ("value", "amount", "count", "total", "distance", "glasses", "minutes")
NOTE_WORDS = ("note", "comment", "description", "memo")
DELIMITER_NAMES = {",": "comma", ";": "semicolon", "\t": "tab"}

ISO_DATE = re.compile(r"(\d{4})-(\d{2})-(\d{2})([T ]\d{2}:\d{2}(:\d{2})?)?")
SLASH_DATE = re.compile(r"(\d{1,2})/(\d{1,2})/(\d{4})")
NUMBER = re.compile(r"[-+]?(\d{1,3}(,\d{3})+|\d+)(\.\d+)?")


def decode(data):
    """File bytes -> text: UTF-8 if it can, otherwise Latin-1."""
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return data.decode("latin-1")


def pick_delimiter(first_line):
    """",", ";" or "\\t": whichever the line has most of ("," on a tie or if none)."""
    return max([",", ";", "\t"], key=first_line.count)


def read_table(text):
    """[header, rows]. Raises ValueError if fewer than 2 rows have anything in them."""
    text = text.removeprefix("﻿")
    first_line = text.splitlines()[0] if text else ""
    reader = csv.reader(io.StringIO(text), delimiter=pick_delimiter(first_line))
    rows = [row for row in reader if any(cell.strip() for cell in row)]
    if len(rows) < 2:
        raise ValueError("This CSV has no rows of data.")
    return [[cell.strip() for cell in rows[0]], rows[1:]]


def real_date(year, month, day):
    try:
        datetime.date(year, month, day)
    except ValueError:
        return False
    return True


def looks_like_date(text):
    """
    True for a real date written:
      2026-12-07, optionally followed by a time ("2026-12-07 08:30", "2026-12-07T08:30:00")
      12/7/2026 or 7/12/2026 (two numbers from 1 to 31, at least one of them 12 or less)
    Spaces around the text don't matter.
    """
    text = text.strip()
    iso = ISO_DATE.fullmatch(text)
    if iso:
        return real_date(int(iso[1]), int(iso[2]), int(iso[3]))
    slash = SLASH_DATE.fullmatch(text)
    if slash:
        a, b, year = int(slash[1]), int(slash[2]), int(slash[3])
        return real_date(year, a, b) or real_date(year, b, a)
    return False


def looks_like_number(text):
    """True for "5", "-3", "2.75", "1,234" or "1,234.5" (spaces around are fine)."""
    return NUMBER.fullmatch(text.strip()) is not None


def guess_source(header):
    """"strava", "garmin" or "table"."""
    names = set(header)
    if {"Activity ID", "Activity Date", "Activity Type"} <= names:
        return "strava"
    if {"Activity Type", "Date", "Title"} <= names:
        return "garmin"
    return "table"


def guess_columns(header, rows):
    """
    {"date": index, "value": index, "notes": index}, each None if not found.

    - date: the first column whose name contains a DATE_WORDS word (any case);
      if none, the first column where most cells look like dates.
    - notes: the first column whose name contains a NOTE_WORDS word.
    - value: the first column whose name contains a VALUE_WORDS word, if it
      isn't already the date or notes column; otherwise the first column
      that isn't, where most cells look like numbers.

    "Most cells": at least 80% of the non-empty cells in the first 20 rows,
    and at least one non-empty cell.
    """
    lower = [name.lower() for name in header]
    sample = rows[:20]

    def named(words):
        return next((i for i, name in enumerate(lower) if any(word in name for word in words)), None)

    def mostly(index, test):
        cells = [row[index] for row in sample if index < len(row) and row[index].strip()]
        return bool(cells) and sum(1 for cell in cells if test(cell)) >= 0.8 * len(cells)

    date = named(DATE_WORDS)
    if date is None:
        date = next((i for i in range(len(header)) if mostly(i, looks_like_date)), None)
    notes = named(NOTE_WORDS)
    taken = {date, notes}
    value = named(VALUE_WORDS)
    if value is None or value in taken:
        value = next((i for i in range(len(header))
                      if i not in taken and mostly(i, looks_like_number)), None)
    return {"date": date, "value": value, "notes": notes}


def describe(text):
    """The detective's report, as a list of lines."""
    header, rows = read_table(text)
    guess = guess_columns(header, rows)
    first_line = text.lstrip("﻿").splitlines()[0] if text.strip() else ""
    lines = [
        f"Source: {guess_source(header)}",
        f"Delimiter: {DELIMITER_NAMES[pick_delimiter(first_line)]}",
        f"Columns: {', '.join(header)}",
    ]
    for role in ("date", "value", "notes"):
        index = guess[role]
        found = "none" if index is None else f"column {index + 1} ({header[index]})"
        lines.append(f"{role.capitalize()}: {found}")
    lines.append(f"Rows: {len(rows)}")
    return lines


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python3 detective.py FILE.csv")
    try:
        with open(sys.argv[1], "rb") as file:
            text = decode(file.read())
    except OSError:
        sys.exit(f"detective: can't read {sys.argv[1]}")
    try:
        print("\n".join(describe(text)))
    except ValueError as error:
        sys.exit(f"detective: {error}")


if __name__ == "__main__":
    main()
