"""
detective.py: work out what's inside a CSV file.

    python3 detective.py export.csv
"""

import csv
import io
import re
import sys

DATE_WORDS = ("date", "day", "timestamp", "when")
VALUE_WORDS = ("value", "amount", "count", "total", "distance", "glasses", "minutes")
NOTE_WORDS = ("note", "comment", "description", "memo")
DELIMITER_NAMES = {",": "comma", ";": "semicolon", "\t": "tab"}


def decode(data):
    """File bytes -> text: UTF-8 if it can, otherwise Latin-1."""
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return data.decode("latin-1")


def pick_delimiter(first_line):
    """",", ";" or "\\t": whichever the line has most of ("," on a tie or if none)."""
    # TODO
    return ","


def read_table(text):
    """[header, rows]. Raises ValueError if fewer than 2 rows have anything in them."""
    # TODO
    return [[], []]


def looks_like_date(text):
    """
    True for a real date written:
      2026-12-07, optionally followed by a time ("2026-12-07 08:30", "2026-12-07T08:30:00")
      12/7/2026 or 7/12/2026 (two numbers from 1 to 31, at least one of them 12 or less)
    Spaces around the text don't matter.
    """
    # TODO
    return False


def looks_like_number(text):
    """True for "5", "-3", "2.75", "1,234" or "1,234.5" (spaces around are fine)."""
    # TODO
    return False


def guess_source(header):
    """"strava", "garmin" or "table"."""
    # TODO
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
    # TODO
    return {"date": None, "value": None, "notes": None}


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
