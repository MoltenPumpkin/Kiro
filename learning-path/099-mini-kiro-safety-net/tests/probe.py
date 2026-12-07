"""
probe.py: tries backup.py in a temporary folder.

scenario(steps) starts with a folder holding minikiro.db (Water, a count,
at 2 on 7 December 2026; Sleep, a number, at 7.5) and an empty backups/.
Each step is a list:

  ["backup", TIME]           backup.backup("minikiro.db", "backups", now=TIME)
  ["backup", TIME, KEEP]     the same with keep=KEEP
  ["list"]                   backup.list_backups("backups")
  ["files"]                  every file in backups/, sorted
  ["add", N]                 log N more glasses of Water on 7 December
  ["water"]                  Water's value on 7 December in minikiro.db
  ["water_in", NAME]         Water's value in backups/NAME
  ["restore", NAME, TIME]    backup.restore("backups/NAME", "minikiro.db", now=TIME)
  ["restore_db"]             backup.restore("minikiro.db", "minikiro.db")
  ["write", NAME, TEXT]      write a text file into backups/
  ["other_db", NAME]         put an SQLite file that isn't mini-Kiro's into backups/
  ["remove_db"]              delete minikiro.db

TIME is like "2026-12-07T03:00:00". Each step gives what it returned, or
{"error": "ErrorName"}.
"""

import datetime
import json
import os
import pathlib
import sqlite3
import tempfile

import harness  # noqa: F401  (puts your project on the import path)
import backup
import db
import store


def water(path):
    con = db.connect(str(path))
    try:
        return next(m["value"] for m in store.day(con, "2026-12-07") if m["name"] == "Water")
    finally:
        con.close()


def step(folder, name, *args):
    data, backups = folder / "minikiro.db", folder / "backups"
    when = lambda text: datetime.datetime.fromisoformat(text)
    if name == "backup":
        return backup.backup(data, backups, *(args[1:2]), now=when(args[0]))
    if name == "list":
        return backup.list_backups(backups)
    if name == "files":
        return sorted(path.name for path in backups.iterdir()) if backups.is_dir() else []
    if name == "add":
        con = db.connect(str(data))
        store.log(con, "Water", "2026-12-07", "add", args[0])
        con.close()
        return None
    if name == "water":
        return water(data)
    if name == "water_in":
        return water(backups / args[0])
    if name == "restore":
        return backup.restore(backups / args[0], data, now=when(args[1]))
    if name == "restore_db":
        return backup.restore(data, data)
    if name == "write":
        backups.mkdir(exist_ok=True)
        (backups / args[0]).write_text(args[1], encoding="utf-8")
        return None
    if name == "other_db":
        backups.mkdir(exist_ok=True)
        con = sqlite3.connect(backups / args[0])
        con.execute("CREATE TABLE notes (text TEXT)")
        con.commit()
        con.close()
        return None
    if name == "remove_db":
        data.unlink()
        return None
    raise ValueError(f"unknown step {name}")


def scenario(steps):
    with tempfile.TemporaryDirectory() as folder:
        folder = pathlib.Path(folder)
        con = db.connect(str(folder / "minikiro.db"))
        store.create_metric(con, "Water")
        store.create_metric(con, "Sleep", "number")
        store.log(con, "Water", "2026-12-07", "add", 2)
        store.log(con, "Sleep", "2026-12-07", "set", 7.5)
        con.close()
        (folder / "backups").mkdir()
        results = []
        here = os.getcwd()
        os.chdir(folder)
        try:
            for name, *args in steps:
                try:
                    results.append(json.loads(json.dumps(step(folder, name, *args))))
                except Exception as error:
                    results.append({"error": type(error).__name__})
        finally:
            os.chdir(here)
        return results
