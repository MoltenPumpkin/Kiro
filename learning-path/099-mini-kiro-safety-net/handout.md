# 099 · mini-Kiro Safety Net

**Unit 10: Rebuild mini-Kiro, then level it up** · Assignment 99 of 100 · Type: **Extend** · Time: about 110 minutes

## Mission

Everything you've logged lives in one file, `minikiro.db`. One bad
command, one dying disk, and it's gone. Build mini-Kiro a **safety net**:
`backup.py` makes a checked copy of the database, keeps the newest seven,
restores one (keeping the current state first, so even a restore can be
undone), and writes the systemd units that make a backup every night by
themselves.

## What you'll learn

- SQLite's **backup API** (`con.backup(target)`): a consistent copy, even
  while the server writes.
- Checking a database file: `PRAGMA integrity_check`, its tables, its
  `user_version`.
- Rotating files by name: dated names that sort by time, keep the newest N.
- A **systemd timer**: `OnCalendar=`, `Persistent=true`, and a `oneshot`
  service.
- Opening a database read-only with a URI (`file:...?mode=ro`).

## Why it matters

Kiro keeps everything in `my_data.db`. Its README offers two ways to back
it up: **Backup (JSON)** on the Entries page (`python3 app.py export
backup.json`), or copying `my_data.db` while Kiro is stopped. `kiro.py`
already runs Kiro under systemd; a timer is the natural next step. A
backup you've never restored is only a hope, which is why this assignment
tests the restore as hard as the backup. Copying the file with `cp` while
the server writes can catch it halfway through a change; the backup API
can't.

## The concept

**The backup API:**

```python
# Copying a recipe box's database, safely, while it's in use.
source = sqlite3.connect("recipes.db")
target = sqlite3.connect("recipes-copy.db")
source.backup(target)          # page by page, as one consistent snapshot
source.close()
target.close()
```

**Is it a good copy?** Open it read-only (so checking can't change it)
and ask:

```python
con = sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True)
con.execute("PRAGMA integrity_check").fetchone()[0]          # "ok" if healthy
```

A file that isn't a database at all raises `sqlite3.DatabaseError` on the
first query.

**Names that sort.** `minikiro-2026-12-07-030000.db` sorts by date as
plain text, so `sorted(names, reverse=True)[7:]` is everything older than
the newest seven.

**A systemd timer** is two units: a `.service` that does the job once
(`Type=oneshot`) and a `.timer` that starts it:

```ini
[Timer]
OnCalendar=*-*-* 03:00:00      # every day at 3 a.m.
Persistent=true                # computer was off at 3? run it at the next start
```

## Your tasks

The starter is mini-Kiro after 98, plus `backup.py`: its command line
(`make`, `list`, `restore`, `timer`) and 89's `unit_escape` / `unit_quote`
are written; the seven functions marked `TODO` are yours.

1. `list_backups(folder)`: names matching `minikiro-YYYY-MM-DD-HHMMSS.db`
   (use `NAME`), newest first; `[]` for a missing folder.
2. `check(path)`: `FileNotFoundError` if there's no file; `ValueError` if
   it isn't a database, isn't healthy, lacks the `metrics` and `entries`
   tables, or has a `user_version` higher than `len(db.MIGRATIONS)`.
   Returns the number of metrics. Open it read-only.
3. `prune(folder, keep)`: deletes all but the newest `keep` backups;
   returns the deleted names (newest first). Other files stay.
4. `copy_database(source, target)`: the backup API.
5. `backup(db_path, folder, keep=7, now=None)`: `FileNotFoundError` if there's
   no database; `FileExistsError` if the name is taken; copies, checks the
   copy (deleting it if bad), prunes. Returns `{"made", "removed"}`.
6. `restore(backup_path, db_path, now=None)`: refuses the database itself
   (`ValueError`), checks the backup, copies the current database to
   `before-restore-YYYY-MM-DD-HHMMSS.db` next to the backup (never
   pruned), copies the backup in, then `db.connect()` to migrate it.
   Returns `{"restored", "saved_first", "metrics"}`.
7. `timer_units(folder, python, at="03:00")`: the two units, exactly as
   in "The timer" case.
8. Tests in `tests/test_backup.py`, using a temporary folder and fixed
   `now` values.
9. On Linux, try it for real: save `python3 backup.py timer`'s output into
   the two files in `~/.config/systemd/user/`, then
   `systemctl --user daemon-reload`,
   `systemctl --user enable --now minikiro-backup.timer` and
   `systemctl --user list-timers`.

## Done when

All 14 cases in `examples/EXAMPLES.md` pass and your own tests pass.
Three of them:

| Case | Result |
|------|--------|
| nine nightly backups | the newest seven stay; 1 and 2 December are removed |
| back up, add 5, restore | Water is back to `2.0`; `before-restore-...` holds `7.0` |
| restore `junk.db` | `ValueError`, and Water is still `2.0` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add `python3 backup.py verify`: run `check()` on every backup and print
which are healthy. Then, on purpose, damage one (`truncate -s 4096` a
copy of a backup) and see what `PRAGMA integrity_check` says about it.

## Reflect

- Your backups sit on the same disk as the database. Which disasters do
  they protect against, and which don't they? Where else could a copy go?
- Why does `restore` save the current database first, and why is that
  copy never pruned?
- How would you know if the nightly timer had silently stopped working?

## Hints

<details><summary>Hint 1</summary>

`list_backups`: `sorted((p.name for p in folder.iterdir() if NAME.match(p.name)), reverse=True)`.

</details>

<details><summary>Hint 2</summary>

Wrap the whole of `check()`'s database work in
`try: ... except sqlite3.DatabaseError as error: raise ValueError(...) from None`,
and close the connection in a `finally`.

</details>

<details><summary>Hint 3</summary>

Compare `backup_path.resolve() == db_path.resolve()` before anything
else in `restore()`: copying a database onto itself waits forever for a
lock it already holds.

</details>
