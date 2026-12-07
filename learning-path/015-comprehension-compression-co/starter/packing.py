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
    result = []
    for item in items:
        if item["packed"] == False:
            result.append(item["name"])
    return result


def heavy_items(items, limit=1.0):
    """Return the names of items heavier than `limit` kg, in list order."""
    result = []
    for item in items:
        w = item["weight"]
        if w > limit:
            n = item["name"]
            result.append(n)
    return result


def weights(items):
    """Return a dictionary of name -> weight."""
    result = {}
    for item in items:
        result[item["name"]] = item["weight"]
    return result


def total_weight(items):
    """Return the total weight, rounded to 2 decimal places."""
    total = 0
    for item in items:
        total = total + item["weight"]
    total = round(total, 2)
    return total


def shout_labels(items):
    """Return a label like "TENT!" for each item."""
    labels = []
    for item in items:
        label = item["name"].upper()
        label = label + "!"
        labels.append(label)
    return labels


def packed_count(items):
    """Return how many items are packed."""
    count = 0
    for item in items:
        if item["packed"] == True:
            count = count + 1
    return count
