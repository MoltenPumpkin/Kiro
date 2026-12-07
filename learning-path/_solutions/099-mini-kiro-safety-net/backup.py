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
import sqlite3
import sys

import db

NAME = re.compile(r"^minikiro-\d{4}-\d{2}-\d{2}-\d{6}\.db$")
KEEP = 7


def backup_name(now):
    return now.strftime("minikiro-%Y-%m-%d-%H%M%S.db")


def list_backups(folder):
    """The backups in `folder`, newest first (other files are ignored)."""
    folder = pathlib.Path(folder)
    if not folder.is_dir():
        return []
    return sorted((path.name for path in folder.iterdir() if NAME.match(path.name)), reverse=True)


def check(path):
    """
    Raise ValueError unless `path` is a healthy mini-Kiro database that
    this mini-Kiro can open. Returns how many metrics it holds.
    """
    path = pathlib.Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"no file at {path}")
    try:
        con = sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True)
        try:
            if con.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
                raise ValueError(f"{path.name} is damaged")
            tables = {row[0] for row in con.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
            if not {"metrics", "entries"} <= tables:
                raise ValueError(f"{path.name} isn't a mini-Kiro database")
            if con.execute("PRAGMA user_version").fetchone()[0] > len(db.MIGRATIONS):
                raise ValueError(f"{path.name} is from a newer mini-Kiro")
            return con.execute("SELECT COUNT(*) FROM metrics").fetchone()[0]
        finally:
            con.close()
    except sqlite3.DatabaseError as error:
        raise ValueError(f"{path.name} isn't a database ({error})") from None


def prune(folder, keep=KEEP):
    """Delete all but the newest `keep` backups. Returns the names deleted."""
    old = list_backups(folder)[keep:]
    for name in old:
        (pathlib.Path(folder) / name).unlink()
    return old


def copy_database(source, target):
    """Copy the database at `source` over the one at `target` with the backup API."""
    src = sqlite3.connect(f"{pathlib.Path(source).resolve().as_uri()}?mode=ro", uri=True)
    dst = sqlite3.connect(target)
    try:
        src.backup(dst)
    finally:
        src.close()
        dst.close()


def backup(db_path, folder, keep=KEEP, now=None):
    """
    Copy the database into `folder`, check the copy, then keep only the
    newest `keep`. Returns {"made": name, "removed": [names]}.
    """
    db_path = pathlib.Path(db_path)
    if not db_path.is_file():
        raise FileNotFoundError(f"no database at {db_path}")
    folder = pathlib.Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / backup_name(now or datetime.datetime.now())
    if target.exists():
        raise FileExistsError(f"{target.name} already exists: one backup a second is plenty")
    copy_database(db_path, target)
    try:
        check(target)
    except ValueError:
        target.unlink()
        raise
    return {"made": target.name, "removed": prune(folder, keep)}


def restore(backup_path, db_path, now=None):
    """
    Put a backup in place of the database, after checking it, and after
    copying the database as it is now to before-restore-....db in the
    backup's folder (so a restore can itself be undone; that copy is never
    pruned). Returns {"restored", "saved_first", "metrics"}.
    """
    backup_path, db_path = pathlib.Path(backup_path), pathlib.Path(db_path)
    if db_path.exists() and backup_path.resolve() == db_path.resolve():
        raise ValueError("that's the database itself, not a backup")
    metrics = check(backup_path)
    saved = None
    if db_path.is_file():
        saved = (now or datetime.datetime.now()).strftime("before-restore-%Y-%m-%d-%H%M%S.db")
        copy_database(db_path, backup_path.parent / saved)
    copy_database(backup_path, db_path)
    db.connect(str(db_path)).close()           # brings an older backup up to date
    return {"restored": backup_path.name, "saved_first": saved, "metrics": metrics}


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
    folder = pathlib.PurePosixPath(folder)
    service = f"""[Unit]
Description=Back up mini-Kiro's database

[Service]
Type=oneshot
WorkingDirectory={unit_escape(folder)}
ExecStart={unit_quote(python)} {unit_quote(folder / "backup.py")} make
"""
    timer = f"""[Unit]
Description=Back up mini-Kiro every night

[Timer]
OnCalendar=*-*-* {at}:00
Persistent=true

[Install]
WantedBy=timers.target
"""
    return {"minikiro-backup.service": service, "minikiro-backup.timer": timer}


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
