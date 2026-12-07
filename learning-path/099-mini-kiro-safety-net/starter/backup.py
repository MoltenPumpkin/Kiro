"""
backup.py: copies of mini-Kiro's database, kept tidy, and restoring one.

    python3 backup.py make    [--db minikiro.db] [--to backups] [--keep 7]
    python3 backup.py list    [--to backups]
    python3 backup.py restore FILE [--db minikiro.db]
    python3 backup.py timer   [--python /usr/bin/python3]   prints the systemd units

Backups are named minikiro-YYYY-MM-DD-HHMMSS.db, so sorting the names
sorts them by time. They're made with SQLite's backup API, which copies a
consistent snapshot even while the server is writing.
"""

import argparse
import datetime
import pathlib
import re
import sqlite3  # noqa: F401  (you will need it)
import sys

import db

NAME = re.compile(r"^minikiro-\d{4}-\d{2}-\d{2}-\d{6}\.db$")
KEEP = 7


def backup_name(now):
    return now.strftime("minikiro-%Y-%m-%d-%H%M%S.db")


def list_backups(folder):
    """The backups in `folder`, newest first (other files are ignored)."""
    # TODO
    raise NotImplementedError("list_backups")


def check(path):
    """
    Raise ValueError unless `path` is a healthy mini-Kiro database that
    this mini-Kiro can open. Returns how many metrics it holds.
    """
    # TODO
    raise NotImplementedError("check")


def prune(folder, keep=KEEP):
    """Delete all but the newest `keep` backups. Returns the names deleted."""
    # TODO
    raise NotImplementedError("prune")


def copy_database(source, target):
    """Copy the database at `source` over the one at `target` with the backup API."""
    # TODO
    raise NotImplementedError("copy_database")


def backup(db_path, folder, keep=KEEP, now=None):
    """
    Copy the database into `folder`, check the copy, then keep only the
    newest `keep`. Returns {"made": name, "removed": [names]}.
    """
    # TODO
    raise NotImplementedError("backup")


def restore(backup_path, db_path, now=None):
    """
    Put a backup in place of the database, after checking it, and after
    copying the database as it is now to before-restore-....db in the
    backup's folder (so a restore can itself be undone; that copy is never
    pruned). Returns {"restored", "saved_first", "metrics"}.
    """
    # TODO
    raise NotImplementedError("restore")


# ---- running it every night with systemd ----------------------------------------

def unit_escape(text):
    """Safe inside a unit file, where "%" starts a specifier (assignment 89)."""
    return str(text).replace("%", "%%")


def unit_quote(text):
    """One word for ExecStart= (assignment 89)."""
    text = unit_escape(text).replace("\\", "\\\\").replace('"', '\\"').replace("$", "$$")
    return f'"{text}"'


def timer_units(folder, python="/usr/bin/python3", at="03:00"):
    """The two systemd units, {"minikiro-backup.service": text, "minikiro-backup.timer": text}."""
    # TODO
    raise NotImplementedError("timer_units")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Back up and restore mini-Kiro's database.")
    commands = parser.add_subparsers(dest="command", required=True)
    make = commands.add_parser("make", help="make a backup now")
    make.add_argument("--db", default="minikiro.db")
    make.add_argument("--to", default="backups")
    make.add_argument("--keep", type=int, default=KEEP)
    listing = commands.add_parser("list", help="list the backups, newest first")
    listing.add_argument("--to", default="backups")
    put_back = commands.add_parser("restore", help="put a backup in place of the database")
    put_back.add_argument("file")
    put_back.add_argument("--db", default="minikiro.db")
    timer = commands.add_parser("timer", help="print the systemd units for nightly backups")
    timer.add_argument("--python", default=sys.executable)
    args = parser.parse_args(argv)

    try:
        if args.command == "make":
            result = backup(args.db, args.to, keep=args.keep)
            print(f"made {result['made']}")
            for name in result["removed"]:
                print(f"removed {name}")
        elif args.command == "list":
            names = list_backups(args.to)
            print("\n".join(names) if names else "No backups yet.")
        elif args.command == "restore":
            result = restore(args.file, args.db)
            if result["saved_first"]:
                print(f"saved the database as it was: {result['saved_first']}")
            count = result["metrics"]
            print(f"restored {result['restored']} ({count} {'metric' if count == 1 else 'metrics'})")
        else:
            for name, text in timer_units(pathlib.Path.cwd(), args.python).items():
                print(f"# ~/.config/systemd/user/{name}\n{text}")
    except (OSError, ValueError) as error:
        print(f"backup.py: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
