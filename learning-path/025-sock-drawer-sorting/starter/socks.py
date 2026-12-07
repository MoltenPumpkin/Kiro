"""
socks.py: sorting a sock drawer (and some habit entries, the same way).

A sock is {"name": "ruby", "color": "red", "size": "M"}.
An entry is {"date": "2026-12-01", "value": 2.5}; value may be None.
"""


def group_by_color(socks):
    """Return {color: [sock names]}, colors and names in the order seen."""
    result = {}
    for s in socks:
        c = s["color"]
        if c in result.keys():
            lst = result[c]
            lst.append(s["name"])
            result[c] = lst
        else:
            result[c] = [s["name"]]
    return result


def count_by_size(socks):
    """Return {size: how many socks}, sizes in the order seen."""
    counts = {}
    for s in socks:
        if s["size"] in counts:
            counts[s["size"]] = counts[s["size"]] + 1
        else:
            counts[s["size"]] = 1
    return counts


def lonely_colors(socks):
    """Return the colors with an odd number of socks (one can't be paired),
    in the order first seen."""
    counts = {}
    order = []
    for s in socks:
        if s["color"] not in order:
            order.append(s["color"])
        if s["color"] in counts:
            counts[s["color"]] += 1
        else:
            counts[s["color"]] = 1
    lonely = []
    for c in order:
        if counts[c] % 2 == 1:
            lonely.append(c)
    return lonely


def entries_by_day(entries):
    """Return {date: [values]}, dates in the order seen (None values kept)."""
    days = {}
    for e in entries:
        d = e["date"]
        if d not in days:
            days[d] = []
            days[d].append(e["value"])
        else:
            existing = days[d]
            existing.append(e["value"])
    return days


def daily_totals(entries):
    """Return {date: total of that day's values}, treating None as 0."""
    totals = {}
    for e in entries:
        d = e["date"]
        v = e["value"]
        if v == None:
            v = 0
        if d in totals:
            totals[d] = totals[d] + v
        else:
            totals[d] = v
    return totals
