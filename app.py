"""
===============================================================================
 app.py  -  Kiro from the command line
===============================================================================

 For quick logging from a terminal or a script, without opening the page.
 (To run the app itself, use server.py.)

     python3 app.py log water               add 1 (a count, or "yes")
     python3 app.py log weight 80.5         log a number
     python3 app.py log lift 1 --date 2026-12-05 --time 12:00 --notes "legs"
     python3 app.py metrics                 list your metrics
     python3 app.py show [metric]           print recent entries
     python3 app.py export backup.json      save a full backup
===============================================================================
"""

import argparse
import json
from datetime import date, datetime

from backend import db, store


def command_log(args):
    """Log a value. Counts add to today; yes/no and numbers set it."""
    tracker = args.metric.lower()
    with db.open_db() as con:
        meta = store.get_tracker(con, tracker)      # stops with an error if missing
    day = args.date or date.today().isoformat()

    if meta["kind"] == "boolean" and args.value is not None and args.value <= 0:
        # "No" is the default for a yes/no metric, so logging 0 clears the day.
        store.log(tracker, day, "set", None)
        result = {"value": "no"}
    elif meta["kind"] == "count" and not args.time:
        # Each run adds to the day, timed now so separate runs stay separate.
        value = args.value if args.value is not None else meta["settings"]["step"]
        result = store.log(tracker, day, "add", value, time=datetime.now().strftime("%H:%M"))
    elif args.time or args.notes:
        store.add_entry(tracker, day, value=args.value if args.value is not None else 1,
                        time=args.time or "", notes=args.notes)
        result = {"value": "saved"}
    else:
        result = store.log(tracker, day, "set", args.value if args.value is not None else 1)
    if meta["kind"] == "boolean" and result["value"] not in ("no", "saved"):
        result["value"] = "yes"
    print(f"{tracker} on {day}: {result['value']}")


def command_metrics(args):
    """List every metric with its kind and how many entries it has."""
    trackers = store.list_trackers()
    if not trackers:
        print("No metrics yet. Add one on the Metrics page (python3 server.py).")
    for tracker in trackers:
        unit = f" ({tracker['unit']})" if tracker["unit"] else ""
        print(f"{tracker['name']:<20} {tracker['kind']:<8}{unit:<10} {tracker['entries']} entries")


def command_show(args):
    """Print the most recent entries, optionally for one metric."""
    result = store.list_entries(tracker=args.metric.lower() if args.metric else None, limit=args.limit)
    for entry in result["entries"]:
        time = entry["time"] or "     "
        notes = f"  {entry['notes']}" if entry["notes"] else ""
        print(f"{entry['date']} {time:<8} {entry['tracker']:<16} {entry['value']}{notes}  [{entry['source']}]")
    print(f"({len(result['entries'])} of {result['total']})")


def command_export(args):
    """Write a full backup to a JSON file."""
    with open(args.file, "w", encoding="utf-8") as file:
        json.dump(store.export_json(), file, indent=1)
    print(f"Saved {args.file}")


def main():
    parser = argparse.ArgumentParser(description="Kiro from the command line.")
    commands = parser.add_subparsers(dest="command", required=True)

    log = commands.add_parser("log", help="log a value")
    log.add_argument("metric")
    log.add_argument("value", nargs="?", type=float)
    log.add_argument("--date", help="YYYY-MM-DD (default today)")
    log.add_argument("--time", help="HH:MM")
    log.add_argument("--notes")
    log.set_defaults(run=command_log)

    commands.add_parser("metrics", help="list metrics").set_defaults(run=command_metrics)

    show = commands.add_parser("show", help="print recent entries")
    show.add_argument("metric", nargs="?")
    show.add_argument("--limit", type=int, default=20)
    show.set_defaults(run=command_show)

    export = commands.add_parser("export", help="save a JSON backup")
    export.add_argument("file")
    export.set_defaults(run=command_export)

    args = parser.parse_args()
    db.initialize()
    try:
        args.run(args)
    except LookupError as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
