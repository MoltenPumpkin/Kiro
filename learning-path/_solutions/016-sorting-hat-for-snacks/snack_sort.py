"""
snack_sort.py: the Sorting Hat for snacks.

Each snack is a dictionary: {"name": "popcorn", "rating": 4, "price": 1.5}.
Every function returns a list of snack NAMES (best_value returns one name).
"""

SNACKS = [
    {"name": "popcorn", "rating": 4, "price": 1.5},
    {"name": "chocolate", "rating": 5, "price": 3.0},
    {"name": "apple", "rating": 3, "price": 0.5},
    {"name": "Mochi", "rating": 5, "price": 2.5},
    {"name": "crisps", "rating": 2, "price": 1.5},
]


def by_rating(snacks):
    """Best rated first; equal ratings in alphabetical order."""
    ranked = sorted(snacks, key=lambda s: (-s["rating"], s["name"]))
    return [s["name"] for s in ranked]


def by_price(snacks):
    """Cheapest first; equal prices in alphabetical order."""
    ranked = sorted(snacks, key=lambda s: (s["price"], s["name"]))
    return [s["name"] for s in ranked]


def by_name(snacks):
    """Alphabetical order, ignoring capital letters."""
    return [s["name"] for s in sorted(snacks, key=lambda s: s["name"].lower())]


def top(snacks, n=3):
    """The names of the `n` best rated snacks, in by_rating order."""
    if n <= 0:
        return []
    return by_rating(snacks)[:n]


def best_value(snacks):
    """The name of the snack with the highest rating per unit of price."""
    priced = [s for s in snacks if s["price"] > 0]
    if not priced:
        return None
    return max(priced, key=lambda s: s["rating"] / s["price"])["name"]
