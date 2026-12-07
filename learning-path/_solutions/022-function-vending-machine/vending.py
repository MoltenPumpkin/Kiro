"""
vending.py: the Function Vending Machine.

combine(values, how) turns a list of numbers into one number. `how` names a
button: "sum", "average", "max", "min", "latest" or "count".
None values mean "no value" and are left out of the calculation.
"""


def total(values):
    return sum(values)


def average(values):
    return sum(values) / len(values)


def latest(values):
    return values[-1]


BUTTONS = {
    "sum": total,
    "average": average,
    "max": max,
    "min": min,
    "latest": latest,
    "count": len,
}


def combine(values, how="sum"):
    """Combine `values` with the button called `how`."""
    if how not in BUTTONS:
        raise ValueError(f"unknown button: {how!r}")
    if how == "count":
        return len(values)
    values = [v for v in values if v is not None]
    if not values:
        return None
    return BUTTONS[how](values)


def register(name, function):
    """Add a new button called `name` that runs `function(values)`."""
    BUTTONS[name] = function


def buttons():
    """Return the names of all buttons in alphabetical order."""
    return sorted(BUTTONS)
