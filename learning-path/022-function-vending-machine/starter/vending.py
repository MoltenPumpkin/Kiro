"""
vending.py: the Function Vending Machine.

combine(values, how) turns a list of numbers into one number. `how` names a
button: "sum", "average", "max", "min" (and soon "latest" and "count").
None values mean "no value" and are left out of the calculation.
"""


def total(values):
    return sum(values)


def average(values):
    return sum(values) / len(values)


BUTTONS = {
    "sum": total,
    "average": average,
    "max": max,
    "min": min,
    # TODO 1: "latest"
}


def combine(values, how="sum"):
    """Combine `values` with the button called `how`.

    Raises ValueError for an unknown button. Returns None when there are no
    values to combine (except "count", which returns 0).
    """
    if how not in BUTTONS:
        raise ValueError(f"unknown button: {how!r}")
    # TODO 2: "count" counts every entry, None included
    values = [v for v in values if v is not None]
    if not values:
        return None
    return BUTTONS[how](values)


def register(name, function):
    """Add a new button called `name` that runs `function(values)`."""
    # TODO 3


def buttons():
    """Return the names of all buttons in alphabetical order."""
    return []  # TODO 3
