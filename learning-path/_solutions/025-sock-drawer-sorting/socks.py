"""
socks.py: sorting a sock drawer (and some habit entries, the same way).

A sock is {"name": "ruby", "color": "red", "size": "M"}.
An entry is {"date": "2026-12-01", "value": 2.5}; value may be None.
"""

from collections import Counter, defaultdict


def group_by_color(socks):
    """Return {color: [sock names]}, colors and names in the order seen."""
    groups = {}
    for sock in socks:
        groups.setdefault(sock["color"], []).append(sock["name"])
    return groups


def count_by_size(socks):
    """Return {size: how many socks}, sizes in the order seen."""
    return dict(Counter(sock["size"] for sock in socks))


def lonely_colors(socks):
    """Return the colors with an odd number of socks (one can't be paired),
    in the order first seen."""
    counts = Counter(sock["color"] for sock in socks)
    return [color for color, count in counts.items() if count % 2 == 1]


def entries_by_day(entries):
    """Return {date: [values]}, dates in the order seen (None values kept)."""
    days = defaultdict(list)
    for entry in entries:
        days[entry["date"]].append(entry["value"])
    return dict(days)


def daily_totals(entries):
    """Return {date: total of that day's values}, treating None as 0."""
    return {
        day: sum(value for value in values if value is not None)
        for day, values in entries_by_day(entries).items()
    }
