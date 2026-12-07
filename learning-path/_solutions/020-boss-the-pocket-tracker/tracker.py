"""
tracker.py: a pocket habit tracker that remembers.

    python3 tracker.py log water 1.5 [--date 2026-12-07] [--set]
    python3 tracker.py show [water] [--days 7] [--today 2026-12-07]
    python3 tracker.py export report.txt [--days 7] [--today 2026-12-07]

Entries live in tracker.json in the current folder:
    {"entries": [{"metric": "water", "date": "2026-12-07", "value": 1.5}, ...]}
"""

import argparse
import json
import sys
from datetime import date, timedelta
from pathlib import Path

DATA_FILE = Path("tracker.json")


def number(value):
    """Format a number without a pointless ".0": 2.0 -> "2", 1.5 -> "1.5"."""
    return f"{value:g}"


def load(path):
    """Return the list of entries saved at `path` ([] if the file doesn't exist)."""
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))["entries"]


def save(path, entries):
    """Save the entries to `path` as {"entries": [...]}."""
    path.write_text(json.dumps({"entries": entries}, indent=2) + "\n", encoding="utf-8")


def parse_day(text):
    """Return the `date` for an ISO date string, or exit with a message."""
    try:
        return date.fromisoformat(text)
    except ValueError:
        sys.exit("error: dates look like 2026-12-07")


def day_totals(entries, metric):
    """Return {date_string: total value} for one metric, in date order."""
    totals = {}
    for entry in entries:
        if entry["metric"] == metric:
            totals[entry["date"]] = totals.get(entry["date"], 0) + entry["value"]
    return {day: totals[day] for day in sorted(totals)}


def report(entries, metrics, today, days):
    """Return the lines of the table for each metric in `metrics`."""
    lines = []
    for metric in metrics:
        totals = day_totals(entries, metric)
        lines.append(metric)
        found = []
        for i in range(days - 1, -1, -1):
            day = (today - timedelta(days=i)).isoformat()
            if day in totals:
                found.append((day, totals[day]))
                lines.append(f"  {day}  {number(totals[day])}")
            else:
                lines.append(f"  {day}  -")
        if found:
            total = sum(value for day, value in found)
            best_day, best = max(found, key=lambda pair: pair[1])
            lines.append(f"  total {number(total)}, best {number(best)} on {best_day}")
        else:
            lines.append(f"  nothing in these {days} days")
    return lines


def command_log(args):
    """Log a value (see the starter for the exact rules)."""
    metric = args.metric.strip().lower()
    if not metric:
        sys.exit("error: a metric needs a name")
    day = parse_day(args.date).isoformat() if args.date else date.today().isoformat()
    entries = load(DATA_FILE)
    if args.set:
        entries = [e for e in entries if not (e["metric"] == metric and e["date"] == day)]
    entries.append({"metric": metric, "date": day, "value": args.value})
    save(DATA_FILE, entries)
    if args.set:
        print(f"Set {metric} to {number(args.value)} on {day}.")
    else:
        total = day_totals(entries, metric)[day]
        print(f"Logged {number(args.value)} {metric} on {day} (day total: {number(total)}).")


def chosen_metrics(entries, metric):
    """The metrics to report: one, or all of them sorted by name."""
    if metric:
        return [metric.strip().lower()]
    return sorted({e["metric"] for e in entries})


def report_settings(args):
    """Check --days and --today; return (today, days)."""
    if args.days < 1:
        sys.exit("error: --days must be at least 1")
    today = parse_day(args.today) if args.today else date.today()
    return today, args.days


def command_show(args):
    """Print the report for every metric, or for one."""
    today, days = report_settings(args)
    entries = load(DATA_FILE)
    if not entries:
        print("Nothing logged yet.")
        return
    metrics = chosen_metrics(entries, args.metric)
    if metrics[0] not in {e["metric"] for e in entries}:
        print(f"No entries for '{metrics[0]}'.")
        return
    for line in report(entries, metrics, today, days):
        print(line)


def command_export(args):
    """Write the report for every metric to a file."""
    today, days = report_settings(args)
    entries = load(DATA_FILE)
    metrics = chosen_metrics(entries, None)
    lines = report(entries, metrics, today, days)
    Path(args.file).write_text("\n".join(lines) + "\n", encoding="utf-8")
    word = "metric" if len(metrics) == 1 else "metrics"
    print(f"Exported {len(metrics)} {word} to {args.file}.")


def build_parser():
    """The parser: log, show and export."""
    parser = argparse.ArgumentParser(prog="tracker.py", description="A pocket habit tracker.")
    commands = parser.add_subparsers(dest="command", required=True)

    log = commands.add_parser("log", help="log a value")
    log.add_argument("metric")
    log.add_argument("value", type=float)
    log.add_argument("--date", help="the day, like 2026-12-07 (default: today)")
    log.add_argument("--set", action="store_true", help="replace the day's value instead of adding")

    show = commands.add_parser("show", help="show recent days")
    show.add_argument("metric", nargs="?")
    show.add_argument("--days", type=int, default=7)
    show.add_argument("--today")

    export = commands.add_parser("export", help="write the report to a file")
    export.add_argument("file")
    export.add_argument("--days", type=int, default=7)
    export.add_argument("--today")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.command == "log":
        command_log(args)
    elif args.command == "show":
        command_show(args)
    elif args.command == "export":
        command_export(args)


if __name__ == "__main__":
    main()
