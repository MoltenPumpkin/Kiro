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
    return []  # TODO


def by_name(snacks):
    """Alphabetical order, ignoring capital letters."""
    return []  # TODO


def top(snacks, n=3):
    """The names of the `n` best rated snacks, in by_rating order.

    n of 0 or less gives an empty list.
    """
    return []  # TODO


def best_value(snacks):
    """The name of the snack with the highest rating per unit of price.

    Free snacks (price 0) are skipped. If no snack has a price, return None.
    On a tie, the first one in the list wins.
    """
    return None  # TODO
