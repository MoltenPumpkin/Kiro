"""
diner.py: the Function Junction Diner's price helpers.
"""

MENU = {
    "pancakes": 6.5,
    "waffles": 7.0,
    "coffee": 2.5,
    "juice": 3.0,
    "toast": 2.0,
}


def price_of(item):
    """Return the price of one `item` from MENU (0.0 if it isn't on it)."""
    return MENU.get(item.strip().lower(), 0.0)


def line_total(item, qty):
    """Return the price of `qty` of `item`, rounded to 2 decimal places."""
    if qty < 0:
        return 0.0
    return round(price_of(item) * qty, 2)


def receipt_line(item, qty):
    """Return one line of a receipt, such as "2 x pancakes     13.00"."""
    name = item.strip().lower()
    if name not in MENU:
        return f"{qty} x {name:<10} (not on the menu)"
    return f"{qty} x {name:<10}{line_total(item, qty):>8.2f}"


def order_total(order):
    """Return the total of an order dictionary, rounded to 2 decimal places."""
    total = 0.0
    for item in order:
        total += line_total(item, order[item])
    return round(total, 2)


def with_tip(amount, percent=15):
    """Return `amount` plus a `percent` tip, rounded to 2 decimal places."""
    return round(amount * (1 + percent / 100), 2)
