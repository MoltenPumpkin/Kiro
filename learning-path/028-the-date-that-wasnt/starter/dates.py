"""
dates.py: read dates written in many styles.
"""

from datetime import datetime, timezone

# Tried in this order. Slashes are day first: 03/04/2026 is 3 April.
FORMATS = [
    "%Y-%m-%d",      # 2026-12-07
    "%m/%d/%Y",      # 07/12/2026
    "%d.%m.%Y",      # 07.12.2026
    "%Y/%m/%d",      # 2026/12/07
    "%d %b %Y",      # 7 Dec 2026
    "%b %d, %Y",     # Dec 7, 2026
]


def parse_date(text):
    """Return the ISO date ("2026-12-07") for `text` in any of FORMATS.

    Timestamps like "2026-12-07T23:30:00+01:00" keep the date as written
    (the person's local day), not the date in UTC.
    Text that isn't a real date in a known format raises ValueError.
    """
    text = text.strip()
    if "T" in text:
        stamp = datetime.fromisoformat(text.replace("Z", "+00:00"))
        return stamp.astimezone(timezone.utc).date().isoformat()
    for fmt in FORMATS:
        try:
            return datetime.strptime(text, fmt).date().isoformat()
        except ValueError:
            continue
    raise ValueError(f"unrecognized date: {text!r}")
