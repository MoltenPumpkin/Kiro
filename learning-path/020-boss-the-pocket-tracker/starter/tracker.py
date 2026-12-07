"""
tracker.py: a pocket habit tracker that remembers.

    python3 tracker.py log water 1.5 [--date 2026-12-07] [--set]
    python3 tracker.py show [water] [--days 7] [--today 2026-12-07]
    python3 tracker.py export report.txt [--days 7] [--today 2026-12-07]

Entries live in tracker.json in the current folder:
    {"entries": [{"metric": "water", "date": "2026-12-07", "value": 1.5}, ...]}
"""

import argparse
import json
import sys
from datetime import date, timedelta
from pathlib import Path

DATA_FILE = Path("tracker.json")


def number(value):
    """Format a number without a pointless ".0": 2.0 -> "2", 1.5 -> "1.5"."""
    return f"{value:g}"


def load(path):
    """Return the list of entries saved at `path` ([] if the file doesn't exist)."""
    return []  # TODO


def save(path, entries):
    """Save the entries to `path` as {"entries": [...]}, as JSON with
    indent=2, followed by a newline."""
    # TODO


def parse_day(text):
    """Return the `date` for an ISO date string.

    Anything else: exit with the message "error: dates look like 2026-12-07".
    """
    return date.today()  # TODO


def day_totals(entries, metric):
    """Return {date_string: total value} for one metric, in date order."""
    return {}  # TODO


def report(entries, metrics, today, days):
    """Return the lines of the table for each metric in `metrics`.

    For each metric: its name, then one line per day for the `days` days
    ending on `today` (a date), oldest first: two spaces, the date, two
    spaces, then the day's total (with number()) or "-" if nothing was
    logged. Then a summary line for those days:
        "  total 10, best 3.5 on 2026-12-03"   (the first best day on a tie)
    or, if nothing was logged in those days:
        "  nothing in these 3 days"
    """
    return []  # TODO


def command_log(args):
    """Log a value.

    The metric name is stripped and lowercased; an empty name exits with
    "error: a metric needs a name". The date is --date (or today).
    With --set, that day's other entries for the metric are removed first and
    the message is "Set water to 2 on 2026-12-07.". Otherwise:
    "Logged 2 water on 2026-12-07 (day total: 3.5)."
    """
    # TODO


def command_show(args):
    """Print the report for every metric (sorted by name), or for one.

    No entries at all: "Nothing logged yet." An unknown metric:
    "No entries for 'yoga'." --days below 1 exits with
    "error: --days must be at least 1".
    """
    # TODO


def command_export(args):
    """Write the report for every metric to a file, then print
    "Exported 2 metrics to report.txt." ("1 metric" for one)."""
    # TODO


def build_parser():
    """The parser: log, show and export, with the options shown at the top."""
    parser = argparse.ArgumentParser(prog="tracker.py", description="A pocket habit tracker.")
    # TODO: subcommands
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    # TODO: call the right command_... function


if __name__ == "__main__":
    main()
