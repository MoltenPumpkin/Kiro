"""
packing.py: helpers for a camping packing list.

Each item is a dictionary like {"name": "tent", "weight": 2.4, "packed": False}.
Weights are in kilograms.
"""

ITEMS = [
    {"name": "tent", "weight": 2.4, "packed": False},
    {"name": "stove", "weight": 0.9, "packed": False},
    {"name": "map", "weight": 0.1, "packed": True},
    {"name": "sleeping bag", "weight": 1.6, "packed": True},
    {"name": "torch", "weight": 0.2, "packed": True},
]


def unpacked_names(items):
    """Return the names of the items not yet packed, in list order."""
    return [item["name"] for item in items if not item["packed"]]


def heavy_items(items, limit=1.0):
    """Return the names of items heavier than `limit` kg, in list order."""
    return [item["name"] for item in items if item["weight"] > limit]


def weights(items):
    """Return a dictionary of name -> weight."""
    return {item["name"]: item["weight"] for item in items}


def total_weight(items):
    """Return the total weight, rounded to 2 decimal places."""
    return round(sum(item["weight"] for item in items), 2)


def shout_labels(items):
    """Return a label like "TENT!" for each item."""
    return [item["name"].upper() + "!" for item in items]


def packed_count(items):
    """Return how many items are packed."""
    return sum(1 for item in items if item["packed"])
