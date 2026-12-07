"""
heat.py: the Thermometer of Effort.

Turns daily values ({date: value}, value may be None) into heat levels from
0 (no color) to 4 (deepest color), for a calendar heatmap.
"""

import math


def level_range(values):
    """For averages: spread values between the lowest and the highest day."""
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
    """For totals: scale against the goal, or the 90th-percentile day."""
    positive = sorted(v for v in values.values() if v is not None and v > 0)
    high = goal or (positive[int((len(positive) - 1) * 0.9)] if positive else 1)

    def level(v):
        if v is None or v <= 0:
            return 0
        return min(4, max(1, math.ceil(4 * v / high)))

    return {day: level(v) for day, v in values.items()}


def level_presence(values):
    """For yes/no: 4 for any value above 0, else 0."""
    return {day: 4 if v is not None and v > 0 else 0 for day, v in values.items()}


SCALES = {
    "range": level_range,
    "total": level_total,
    "presence": level_presence,
}


def heat_levels(values, scale="range", goal=None):
    """Return {date: level} using the named scale. Unknown scale -> ValueError."""
    if scale not in SCALES:
        raise ValueError(f"unknown scale: {scale!r}")
    if scale == "total":
        return SCALES[scale](values, goal)
    return SCALES[scale](values)
