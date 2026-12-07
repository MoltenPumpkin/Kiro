"""
oracle.py: the Stats Oracle, a mini version of Kiro's overview().

An entry is {"date": "2026-12-07", "value": 2.5} (value may be None).
A metric is {"kind": "number", "aggregate": "sum", "goal": 2}:
    kind        "count", "number" or "boolean"
    aggregate   how a day's entries combine: "sum", "avg", "max", "min",
                "last" or "count"
    goal        a number, or None
"""

from datetime import date, timedelta


def aggregate(values, how):
    """Combine one day's values (oldest first) into the day's value.
    None values are ignored, except by "count". No values -> None."""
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
    """Whether a day's value counts as done: yes for yes/no, non-zero for a
    count, anything for a number."""
    if value is None:
        return False
    if kind in ("boolean", "count"):
        return value != 0
    return True


def streaks(done_dates, today):
    """Return (current, longest) runs of consecutive done days. The current
    run still counts if today isn't done yet but yesterday was."""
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
    """Return the stats for one metric.

    In range (start..end, inclusive):
        days        {date: value} for dates with a value
        total       sum of the values (0 if none)
        average     average of the values, rounded to 2 places (None if none)
        best        largest value (None if none)
        lowest      smallest value (None if none)
        done_days   how many values count as done (is_done)
        goal_days   how many values are >= the goal (0 without a goal)
    All time:
        current_streak, longest_streak   over every done day (streaks)
        latest      {"date": d, "value": v} for the most recent day up to
                    `end` with a value, or None
    """
    kind = metric["kind"]
    goal = metric.get("goal")
    daily = daily_values(entries, metric["aggregate"])

    in_range = {d: v for d, v in daily.items() if start <= d <= end and v is not None}
    values = list(in_range.values())

    return {
        "days": in_range,
        "total": sum(values) if values else 0,
        "average": round(sum(values) / len(values), 2) if values else None,
        # TODO: best, lowest, done_days, goal_days,
        #       current_streak, longest_streak, latest
    }
