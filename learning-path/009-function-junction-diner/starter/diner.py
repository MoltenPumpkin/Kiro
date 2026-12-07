"""
diner.py: the Function Junction Diner's price helpers.

Each function below has a docstring saying what it should do. Replace the
`return` lines marked TODO with real code.
"""

MENU = {
    "pancakes": 6.5,
    "waffles": 7.0,
    "coffee": 2.5,
    "juice": 3.0,
    "toast": 2.0,
}


def price_of(item):
    """Return the price of one `item` from MENU.

    Spaces around the name and capital letters don't matter: " Coffee"
    costs the same as "coffee". An item that isn't on the menu costs 0.0.
    """
    return 0.0  # TODO


def line_total(item, qty):
    """Return the price of `qty` of `item`, rounded to 2 decimal places.

    A negative quantity makes no sense, so it gives 0.0.
    """
    return 0.0  # TODO


def receipt_line(item, qty):
    """Return one line of a receipt, such as "2 x pancakes     13.00".

    The quantity, " x ", the cleaned item name padded to 10 characters, then
    the line total right-aligned in 8 characters with 2 decimal places.
    For an item not on the menu, end with " (not on the menu)" instead of a
    price: "1 x pizza      (not on the menu)".
    """
    return ""  # TODO


def order_total(order):
    """Return the total of an `order` like {"coffee": 2, "toast": 1},
    rounded to 2 decimal places. An empty order totals 0.0.
    """
    return 0.0  # TODO


def with_tip(amount, percent=15):
    """Return `amount` plus a `percent` tip, rounded to 2 decimal places."""
    return 0.0  # TODO
