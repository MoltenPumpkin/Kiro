"""
metric.py: a Metric class, like one of Kiro's metrics.
"""


class Metric:
    KINDS = ("count", "number", "boolean")

    def __init__(self, name, kind="number", unit="", goal=None):
        """Create a metric (see the starter for the rules)."""
        name = name.strip().lower()
        if not name:
            raise ValueError("a metric needs a name")
        if kind not in self.KINDS:
            raise ValueError(f"unknown kind: {kind!r}")
        if goal is not None and goal < 0:
            raise ValueError("goals can't be negative")
        self.name = name
        self.kind = kind
        self.unit = unit
        self.goal = goal

    def format(self, value):
        """Return `value` as text for this metric."""
        if value is None:
            return "-"
        if self.kind == "boolean":
            text = "Yes" if value > 0 else "No"
        elif self.kind == "count":
            text = f"{int(value)}"
        else:
            text = f"{value:g}"
        if self.unit:
            text += " " + self.unit
        return text

    def met_goal(self, value):
        """Return True if `value` meets the goal."""
        if value is None:
            return False
        if self.kind == "boolean":
            return value > 0
        if self.goal is None:
            return False
        return value >= self.goal

    def progress(self, value):
        """Return progress towards the goal, from 0 to 1."""
        if not self.goal or value is None:
            return None
        return round(min(1, value / self.goal), 2)

    def __str__(self):
        parts = [self.kind]
        if self.unit:
            parts.append(self.unit)
        if self.goal is not None:
            parts.append(f"goal {self.goal:g}")
        return f"{self.name} ({', '.join(parts)})"
