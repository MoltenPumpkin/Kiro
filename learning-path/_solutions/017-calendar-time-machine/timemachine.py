"""
timemachine.py: the Calendar Time Machine's control panel.

All dates go in and come out as ISO strings: "YYYY-MM-DD".
Text that isn't a real date raises ValueError.
"""

from datetime import date, timedelta

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def weekday_name(day):
    """Return the weekday of `day`, like "Monday"."""
    return DAYS[date.fromisoformat(day).weekday()]


def add_days(day, n):
    """Return the date `n` days after `day` (before it, if n is negative)."""
    return (date.fromisoformat(day) + timedelta(days=n)).isoformat()


def days_between(start, end):
    """Return the number of days from `start` to `end` (negative if end is earlier)."""
    return (date.fromisoformat(end) - date.fromisoformat(start)).days


def days_until(target, today):
    """Describe how far `target` is from `today`."""
    n = days_between(today, target)
    if n == 0:
        return "today"
    if n == 1:
        return "tomorrow"
    if n == -1:
        return "yesterday"
    if n > 1:
        return f"in {n} days"
    return f"{abs(n)} days ago"


def week_start(day):
    """Return the Monday of the week `day` is in (Monday itself stays put)."""
    d = date.fromisoformat(day)
    return (d - timedelta(days=d.weekday())).isoformat()
