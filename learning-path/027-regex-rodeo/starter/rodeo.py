"""
rodeo.py: lasso valid text with regular expressions.
"""

import re


def is_metric_name(text):
    """True for a lowercase letter followed by up to 29 lowercase letters,
    digits, spaces, "_" or "-". Examples: "water", "push-ups", "sleep 2"."""
    return False  # TODO


def looks_like_date(text):
    """True for text shaped like YYYY-MM-DD (digits only)."""
    return False  # TODO


def parse_color(text):
    """Return a color like "#a1b2c3" from six hex digits, with or without
    "#", any case, spaces around allowed. Anything else: None."""
    return None  # TODO


def parse_time(text):
    """Return "HH:MM" (24-hour) from text like "8:05", "08:05", "8.05",
    "8:05pm" or "12:30 am". Spaces around are fine.

    With am/pm the hour must be 1-12 ("12am" is 00, "12pm" is 12).
    Impossible times (25:00, 9:75, 13pm) or other text: None.
    """
    return None  # TODO


def find_numbers(text):
    """Return every number in `text` as a float, in order.
    Negatives ("-3") and decimals ("5.2") included."""
    return []  # TODO
