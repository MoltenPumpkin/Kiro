"""
metric.py: a Metric class, like one of Kiro's metrics.

    water = Metric("Water", kind="number", unit="L", goal=2)
    water.format(1.5)      -> "1.5 L"
    water.met_goal(2.5)    -> True
    water.progress(1.5)    -> 0.75
    str(water)             -> "water (number, L, goal 2)"
"""


class Metric:
    KINDS = ("count", "number", "boolean")

    def __init__(self, name, kind="number", unit="", goal=None):
        """Create a metric.

        name   stripped and lowercased; empty -> ValueError("a metric needs a name")
        kind   one of KINDS, else ValueError(f"unknown kind: {kind!r}")
        unit   text shown after values, like "L" ("" for none)
        goal   a number or None; a negative goal -> ValueError("goals can't be negative")
        """
        # TODO

    def format(self, value):
        """Return `value` as text for this metric.

        None -> "-" (no unit). Yes/no metrics: "Yes" for a value above 0,
        otherwise "No". Counts: a whole number ("3"). Numbers: f"{value:g}"
        ("1.5", "2"). Then " " + unit, if there is a unit.
        """
        return ""  # TODO

    def met_goal(self, value):
        """Return True if `value` meets the goal.

        No value -> False. Yes/no metrics: any value above 0 (the goal is
        ignored). Others: False without a goal, else value >= goal.
        """
        return False  # TODO

    def progress(self, value):
        """Return how far `value` is towards the goal, from 0 to 1, rounded to
        2 decimal places. Above the goal still gives 1. No goal, a goal of 0,
        or no value -> None."""
        return None  # TODO

    def __str__(self):
        """Like "water (number, L, goal 2)"; the unit and goal only if set:
        "push-ups (count)"."""
        return ""  # TODO
