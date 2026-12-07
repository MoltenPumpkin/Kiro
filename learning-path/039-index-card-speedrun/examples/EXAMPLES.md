# Examples: 039 Index Card Speedrun

Each case calls `play(steps)` from `tests/probe.py` on a fresh, empty events table (see assignment 31). `uses_index` steps pass the SQL text and its parameters.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| The day search, before and after | `play([['uses_index', 'SELECT id, value FROM events WHERE kind = ? AND day = ? ORDER BY id', ['run', '2026-12-07']], ['add_indexes'], ['uses_index', 'SELECT id, value FROM events WHERE kind = ? AND day = ? ORDER BY id', ['run', '2026-12-07']]])` | `[False, None, True]` |
| Counting by kind uses a covering index | `play([['add_indexes'], ['uses_index', 'SELECT COUNT(*) FROM events WHERE kind = ?', ['swim']]])` | `[None, True]` |
| Importing twice | `play([['add_indexes'], ['import_event', 'strava', '123', 'run', '2026-12-07', 5.2], ['import_event', 'strava', '123', 'run', '2026-12-07', 5.2], ['count_kind', 'run']])` | `[None, True, False, 1]` |
| The same id from two sources | `play([['add_indexes'], ['import_event', 'strava', '123', 'run', '2026-12-07', 5.2], ['import_event', 'garmin', '123', 'run', '2026-12-07', 5.2]])` | `[None, True, True]` |
| Same results with an index | `play([['fill', 12], ['events_on', 'swim', '2020-01-06'], ['add_indexes'], ['events_on', 'swim', '2020-01-06']])` | `[12, [[6, 5.0]], None, [[6, 5.0]]]` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Manual events can repeat | `play([['add_indexes'], ['import_event', 'manual', None, 'walk', '2026-12-07', 1], ['import_event', 'manual', None, 'walk', '2026-12-07', 1], ['count_kind', 'walk']])` | `[None, True, True, 2]` |
| Adding the indexes twice | `play([['add_indexes'], ['add_indexes']])` | `[None, None]` |
| The index can't help a search by day alone | `play([['add_indexes'], ['uses_index', 'SELECT id, value FROM events WHERE day = ?', ['2026-12-07']]])` | `[None, False]` |
| Without the index, duplicates get in | `play([['import_event', 'strava', '123', 'run', '2026-12-07', 5.2], ['import_event', 'strava', '123', 'run', '2026-12-07', 5.2], ['count_kind', 'run']])` | `[True, True, 2]` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Planning broken SQL | `play([['uses_index', 'SELECT FROM WHERE', []]])` | `[{'error': 'OperationalError'}]` |
| A unique index on a table with duplicates | `play([['add_event', 'run', '2026-12-07', 5, 'strava', '123'], ['add_event', 'run', '2026-12-07', 5, 'strava', '123'], ['add_indexes']])` | `[1, 2, {'error': 'IntegrityError'}]` |
