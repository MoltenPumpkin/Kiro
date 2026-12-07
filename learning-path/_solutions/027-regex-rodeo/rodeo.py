"""
rodeo.py: lasso valid text with regular expressions.
"""

import re


def is_metric_name(text):
    """True for a lowercase letter followed by up to 29 allowed characters."""
    return re.fullmatch(r"[a-z][a-z0-9 _-]{0,29}", text) is not None


def looks_like_date(text):
    """True for text shaped like YYYY-MM-DD (digits only)."""
    return re.fullmatch(r"\d{4}-\d{2}-\d{2}", text) is not None


def parse_color(text):
    """Return a color like "#a1b2c3", or None."""
    m = re.fullmatch(r"#?([0-9a-fA-F]{6})", text.strip())
    return "#" + m.group(1).lower() if m else None


def parse_time(text):
    """Return "HH:MM" (24-hour), or None."""
    m = re.fullmatch(r"(\d{1,2})[:.](\d{2})\s*(am|pm)?", text.strip().lower())
    if not m:
        return None
    hour, minute, half = int(m.group(1)), int(m.group(2)), m.group(3)
    if half:
        if not 1 <= hour <= 12:
            return None
        if half == "am" and hour == 12:
            hour = 0
        elif half == "pm" and hour != 12:
            hour += 12
    if hour > 23 or minute > 59:
        return None
    return f"{hour:02d}:{minute:02d}"


def find_numbers(text):
    """Return every number in `text` as a float, in order."""
    return [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", text)]
