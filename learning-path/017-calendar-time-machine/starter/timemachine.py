"""
timemachine.py: the Calendar Time Machine's control panel.

All dates go in and come out as ISO strings: "YYYY-MM-DD".
Text that isn't a real date raises ValueError.
"""

from datetime import date, timedelta

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def weekday_name(day):
    """Return the weekday of `day`, like "Monday"."""
    return ""  # TODO


def add_days(day, n):
    """Return the date `n` days after `day` (before it, if n is negative)."""
    return ""  # TODO


def days_between(start, end):
    """Return the number of days from `start` to `end` (negative if end is earlier)."""
    return 0  # TODO


def days_until(target, today):
    """Describe how far `target` is from `today`:

    "today", "tomorrow", "yesterday", "in 5 days" or "5 days ago".
    """
    return ""  # TODO


def week_start(day):
    """Return the Monday of the week `day` is in (Monday itself stays put)."""
    return ""  # TODO
