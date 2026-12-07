# Examples: 037 Schema Renovation Crew

Each case calls `play(steps)` from `tests/probe.py`. Unlike earlier probes, it starts from an OLD database: `create_old_layout` makes the first release's `notes` table (id, text) holding 'Buy milk' and 'Call Gran'.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Upgrade an old database | `play([['upgrade']])` | `[['create table tags', 'add column notes.pinned', 'add column notes.created']]` |
| The columns after the upgrade | `play([['upgrade'], ['columns', 'notes'], ['columns', 'tags']])` | `[['create table tags', 'add column notes.pinned', 'add column notes.created'], ['id', 'text', 'pinned', 'created'], ['id', 'note_id', 'tag']]` |
| Old notes survive | `play([['upgrade'], ['all_notes']])` | `[['create table tags', 'add column notes.pinned', 'add column notes.created'], [[1, 'Buy milk', 0, ''], [2, 'Call Gran', 0, '']]]` |
| New features work after the upgrade | `play([['upgrade'], ['add_note', 'Pay rent', True], ['tag_note', 3, 'money'], ['all_notes']])` | `[['create table tags', 'add column notes.pinned', 'add column notes.created'], 3, 1, [[1, 'Buy milk', 0, ''], [2, 'Call Gran', 0, ''], [3, 'Pay rent', 1, '']]]` |
| The tables after the upgrade | `play([['tables'], ['upgrade'], ['tables']])` | `[['notes'], ['create table tags', 'add column notes.pinned', 'add column notes.created'], ['notes', 'tags']]` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Upgrading twice | `play([['upgrade'], ['upgrade']])` | `[['create table tags', 'add column notes.pinned', 'add column notes.created'], []]` |
| A new install's tables on an old file (IF NOT EXISTS skips the old notes table, so its columns are still missing) | `play([['create_new_layout'], ['columns', 'notes'], ['upgrade']])` | `[None, ['id', 'text'], ['add column notes.pinned', 'add column notes.created']]` |
| The columns before the upgrade | `play([['columns', 'notes']])` | `[['id', 'text']]` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| A table that doesn't exist | `play([['columns', 'tags'], ['columns', 'nothing_here']])` | `[[], []]` |
| A new feature before the upgrade | `play([['add_note', 'Pay rent', True], ['tag_note', 1, 'home'], ['all_notes']])` | `[{'error': 'OperationalError'}, {'error': 'OperationalError'}, {'error': 'OperationalError'}]` |
| An empty note | `play([['upgrade'], ['add_note', '   ']])` | `[['create table tags', 'add column notes.pinned', 'add column notes.created'], {'error': 'ValueError'}]` |
