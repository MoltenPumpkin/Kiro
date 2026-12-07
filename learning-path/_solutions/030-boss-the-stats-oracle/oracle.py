"""
oracle.py: the Stats Oracle, a mini version of Kiro's overview().

An entry is {"date": "2026-12-07", "value": 2.5} (value may be None).
A metric is {"kind": "number", "aggregate": "sum", "goal": 2}.
"""

from datetime import date, timedelta


def aggregate(values, how):
    """Combine one day's values (oldest first) into the day's value."""
    if how == "count":
        return len(values)
    numbers = [v for v in values if v is not None]
    if not numbers:
        return None
    if how == "avg":
        return sum(numbers) / len(numbers)
    if how == "max":
        return max(numbers)
    if how == "min":
        return min(numbers)
    if how == "last":
        return numbers[-1]
    return sum(numbers)


def is_done(kind, value):
    """Whether a day's value counts as done."""
    if value is None:
        return False
    if kind in ("boolean", "count"):
        return value != 0
    return True


def streaks(done_dates, today):
    """Return (current, longest) runs of consecutive done days."""
    done = set(done_dates)
    current, day = 0, date.fromisoformat(today)
    if day.isoformat() not in done:
        day -= timedelta(days=1)
    while day.isoformat() in done:
        current += 1
        day -= timedelta(days=1)

    longest, run, previous = 0, 0, None
    for text in sorted(done):
        this = date.fromisoformat(text)
        run = run + 1 if previous and this - previous == timedelta(days=1) else 1
        longest = max(longest, run)
        previous = this
    return current, longest


def daily_values(entries, how):
    """Return {date: day value} for every date with entries, in date order."""
    grouped = {}
    for entry in entries:
        grouped.setdefault(entry["date"], []).append(entry["value"])
    return {day: aggregate(grouped[day], how) for day in sorted(grouped)}


def overview(entries, metric, start, end, today):
    """Return the stats for one metric (see the starter for every key)."""
    kind = metric["kind"]
    goal = metric.get("goal")
    daily = daily_values(entries, metric["aggregate"])

    in_range = {d: v for d, v in daily.items() if start <= d <= end and v is not None}
    values = list(in_range.values())

    done_dates = [d for d, v in daily.items() if is_done(kind, v)]
    current, longest = streaks(done_dates, today)
    latest_day = max((d for d in daily if d <= end and daily[d] is not None), default=None)

    return {
        "days": in_range,
        "total": sum(values) if values else 0,
        "average": round(sum(values) / len(values), 2) if values else None,
        "best": max(values, default=None),
        "lowest": min(values, default=None),
        "done_days": sum(1 for v in values if is_done(kind, v)),
        "goal_days": sum(1 for v in values if goal is not None and v >= goal),
        "current_streak": current,
        "longest_streak": longest,
        "latest": {"date": latest_day, "value": daily[latest_day]} if latest_day else None,
    }
