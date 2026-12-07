"""helpers.py: calculations for the moving-day planner."""

HEAVY_KG = 15


def box_label(number, name, weight):
    """Return the label for box number `number`, flagging heavy boxes."""
    label = f"Box {number}: {name.upper()} ({weight} kg)"
    if weight > HEAVY_KG:
        label += " [HEAVY]"
    return label


def total_weight(boxes):
    """Return the total weight of all boxes."""
    total = 0
    for box in boxes:
        total += box[1]
    return total


def heaviest(boxes):
    """Return the [name, weight] of the heaviest box (the first, if tied)."""
    best = boxes[0]
    for box in boxes:
        if box[1] > best[1]:
            best = box
    return best


def plan_trips(boxes, capacity):
    """Return van trips as lists of box names, filling each trip in order.

    Boxes heavier than the van are left out.
    """
    trips = []
    current = []
    current_weight = 0
    for box in boxes:
        name = box[0]
        weight = box[1]
        if weight > capacity:
            continue
        if current_weight + weight > capacity:
            trips.append(current)
            current = []
            current_weight = 0
        current.append(name)
        current_weight += weight
    if current:
        trips.append(current)
    return trips
