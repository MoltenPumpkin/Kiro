"""
heat.py: the Thermometer of Effort.

Turns daily values ({date: value}, value may be None) into heat levels from
0 (no color) to 4 (deepest color), for a calendar heatmap.
"""

import math


def level_range(values):
    """For averages (mood, sleep): spread values between the lowest and the
    highest day. No value -> 0; otherwise 1 to 4. If every value is the same,
    they're all 4."""
    numbers = [v for v in values.values() if v is not None]
    low = min(numbers) if numbers else 0
    high = max(numbers) if numbers else 0

    def level(v):
        if v is None:
            return 0
        if high == low:
            return 4
        return 1 + int(3 * (v - low) / (high - low) + 0.5)   # halves round up

    return {day: level(v) for day, v in values.items()}


def level_total(values, goal=None):
    """For totals (steps, water): no value or 0 or less -> 0. Otherwise
    ceil(4 * value / high), clamped to 1..4, where high is the goal if
    there is one, else the 90th-percentile positive value, else 1."""
    return {day: 0 for day in values}  # TODO


def level_presence(values):
    """For yes/no: 4 for any value above 0, else 0."""
    return {day: 0 for day in values}  # TODO


SCALES = {
    "range": level_range,
    # TODO: "total" and "presence"
}


def heat_levels(values, scale="range", goal=None):
    """Return {date: level} using the named scale. Unknown scale -> ValueError."""
    if scale not in SCALES:
        raise ValueError(f"unknown scale: {scale!r}")
    if scale == "total":
        return SCALES[scale](values, goal)
    return SCALES[scale](values)
