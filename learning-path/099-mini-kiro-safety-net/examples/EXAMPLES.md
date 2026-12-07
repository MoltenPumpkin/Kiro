# Examples: 099 mini-Kiro Safety Net

Most cases use `probe.scenario` (see `tests/probe.py`): a temporary folder with a `minikiro.db` (Water at 2, Sleep at 7.5 on 7 December) and an empty `backups/`. The `backup.py` cases run the script in an empty folder.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A first backup | `scenario([['backup', '2026-12-07T03:00:00'], ['list'], ['water_in', 'minikiro-2026-12-07-030000.db']])` | `[{'made': 'minikiro-2026-12-07-030000.db', 'removed': []}, ['minikiro-2026-12-07-030000.db'], 2.0]` |
| Restoring (The restore keeps the database as it was first, so the restore can be undone.) | `scenario([['backup', '2026-12-07T03:00:00'], ['add', 5], ['water'], ['restore', 'minikiro-2026-12-07-030000.db', '2026-12-07T09:00:00'], ['water'], ['files'], ['water_in', 'before-restore-2026-12-07-090000.db']])` | `[{'made': 'minikiro-2026-12-07-030000.db', 'removed': []}, None, 7.0, {'restored': 'minikiro-2026-12-07-030000.db', 'saved_first': 'before-restore-2026-12-07-090000.db', 'metrics': 2}, 2.0, ['before-restore-2026-12-07-090000.db', 'minikiro-2026-12-07-030000.db'], 7.0]` |
| A week of nights (Nine nightly backups; only the newest seven stay.) | `scenario([['backup', '2026-12-01T03:00:00'], ['backup', '2026-12-02T03:00:00'], ['backup', '2026-12-03T03:00:00'], ['backup', '2026-12-04T03:00:00'], ['backup', '2026-12-05T03:00:00'], ['backup', '2026-12-06T03:00:00'], ['backup', '2026-12-07T03:00:00'], ['backup', '2026-12-08T03:00:00'], ['backup', '2026-12-09T03:00:00'], ['list']])` | `[{'made': 'minikiro-2026-12-01-030000.db', 'removed': []}, {'made': 'minikiro-2026-12-02-030000.db', 'removed': []}, {'made': 'minikiro-2026-12-03-030000.db', 'removed': []}, {'made': 'minikiro-2026-12-04-030000.db', 'removed': []}, {'made': 'minikiro-2026-12-05-030000.db', 'removed': []}, {'made': 'minikiro-2026-12-06-030000.db', 'removed': []}, {'made': 'minikiro-2026-12-07-030000.db', 'removed': []}, {'made': 'minikiro-2026-12-08-030000.db', 'removed': ['minikiro-2026-12-01-030000.db']}, {'made': 'minikiro-2026-12-09-030000.db', 'removed': ['minikiro-2026-12-02-030000.db']}, ['minikiro-2026-12-09-030000.db', 'minikiro-2026-12-08-030000.db', 'minikiro-2026-12-07-030000.db', 'minikiro-2026-12-06-030000.db', 'minikiro-2026-12-05-030000.db', 'minikiro-2026-12-04-030000.db', 'minikiro-2026-12-03-030000.db']]` |
| The timer | `timer_units('/home/sam/mini kiro', '/usr/bin/python3')` | `{'minikiro-backup.service': '[Unit]\nDescription=Back up mini-Kiro\'s database\n\n[Service]\nType=oneshot\nWorkingDirectory=/home/sam/mini kiro\nExecStart="/usr/bin/python3" "/home/sam/mini kiro/backup.py" make\n', 'minikiro-backup.timer': '[Unit]\nDescription=Back up mini-Kiro every night\n\n[Timer]\nOnCalendar=*-*-* 03:00:00\nPersistent=true\n\n[Install]\nWantedBy=timers.target\n'}` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Other files are left alone (Only `minikiro-YYYY-MM-DD-HHMMSS.db` files count as backups; the last backup keeps 2.) | `scenario([['write', 'notes.txt', 'keep me'], ['write', 'minikiro-old.db', 'not a dated backup'], ['backup', '2026-12-01T03:00:00'], ['backup', '2026-12-02T03:00:00'], ['backup', '2026-12-03T03:00:00'], ['backup', '2026-12-04T03:00:00', 2], ['files']])` | `[None, None, {'made': 'minikiro-2026-12-01-030000.db', 'removed': []}, {'made': 'minikiro-2026-12-02-030000.db', 'removed': []}, {'made': 'minikiro-2026-12-03-030000.db', 'removed': []}, {'made': 'minikiro-2026-12-04-030000.db', 'removed': ['minikiro-2026-12-02-030000.db', 'minikiro-2026-12-01-030000.db']}, ['minikiro-2026-12-03-030000.db', 'minikiro-2026-12-04-030000.db', 'minikiro-old.db', 'notes.txt']]` |
| Two backups in the same second | `scenario([['backup', '2026-12-07T03:00:00'], ['backup', '2026-12-07T03:00:00'], ['list']])` | `[{'made': 'minikiro-2026-12-07-030000.db', 'removed': []}, {'error': 'FileExistsError'}, ['minikiro-2026-12-07-030000.db']]` |
| Restoring twice (Undoing a restore: restore the before-restore copy.) | `scenario([['backup', '2026-12-07T03:00:00'], ['add', 1], ['restore', 'minikiro-2026-12-07-030000.db', '2026-12-07T09:00:00'], ['restore', 'before-restore-2026-12-07-090000.db', '2026-12-07T10:00:00'], ['water']])` | `[{'made': 'minikiro-2026-12-07-030000.db', 'removed': []}, None, {'restored': 'minikiro-2026-12-07-030000.db', 'saved_first': 'before-restore-2026-12-07-090000.db', 'metrics': 2}, {'restored': 'before-restore-2026-12-07-090000.db', 'saved_first': 'before-restore-2026-12-07-100000.db', 'metrics': 2}, 3.0]` |

### Listing with no backups

Command:

```bash
python3 backup.py list
```

Output:

```text
No backups yet.
```

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Restoring a file that isn't a database | `scenario([['write', 'junk.db', 'hello'], ['restore', 'junk.db', '2026-12-07T09:00:00'], ['water'], ['files']])` | `[None, {'error': 'ValueError'}, 2.0, ['junk.db']]` |
| Restoring someone else's database | `scenario([['other_db', 'notes.db'], ['restore', 'notes.db', '2026-12-07T09:00:00'], ['water']])` | `[None, {'error': 'ValueError'}, 2.0]` |
| Restoring a backup that isn't there | `scenario([['restore', 'minikiro-2020-01-01-030000.db', '2026-12-07T09:00:00']])` | `[{'error': 'FileNotFoundError'}]` |
| Restoring the database onto itself | `scenario([['restore_db'], ['water']])` | `[{'error': 'ValueError'}, 2.0]` |
| Backing up a database that isn't there | `scenario([['remove_db'], ['backup', '2026-12-07T03:00:00'], ['files']])` | `[None, {'error': 'FileNotFoundError'}, []]` |

### make with no database

Run in an empty folder: there's no `minikiro.db`.

Command:

```bash
python3 backup.py make
```

Output:

```text
(nothing)
```

Exit code `1`. Last error line: `backup.py: no database at minikiro.db`
