"""
streaks.py: streak counting.

`days` is a list of ISO dates ("2026-12-07") on which the goal was met. It
may be in any order and may contain duplicates.
"""

from datetime import date, timedelta


def current_streak(days, today):
    """Return how many days in a row the goal has been met, up to `today`.

    Grace rule: if today isn't done yet, the streak counts up to yesterday
    instead (the day isn't over). A streak that ended before yesterday is 0.
    """
    done = set(days)
    day = date.fromisoformat(today)
    if day.isoformat() not in done:
        day -= timedelta(days=1)
    count = 0
    while day.isoformat() in done:
        count += 1
        day -= timedelta(days=1)
    return count


def longest_streak(days):
    """Return the longest run of consecutive done days ever."""
    ordered = sorted(set(days))
    best = 0
    run = 0
    previous = None
    for text in ordered:
        day = date.fromisoformat(text)
        if previous is not None and day - previous == timedelta(days=1):
            run += 1
        else:
            run = 1
        best = max(best, run)
        previous = day
    return best
