# Examples: 040 Boss: The Storage Engine

Each case calls `play(steps)` (or `play(steps, old)`) from `tests/probe.py`. It runs `set_up` on a fresh database, then each step. A dictionary at the end of a step is passed as keyword arguments. With `old` true, the database starts in the OLD layout with Water and Weight.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Create and list metrics | `play([['create_metric', 'Water'], ['create_metric', ' Weight ', 'number', 'last'], ['create_metric', 'Mood', 'number', 'avg'], ['list_metrics']])` | `['Water', 'Weight', 'Mood', [['Mood', 'number', 'avg'], ['Water', 'count', 'sum'], ['Weight', 'number', 'last']]]` |
| Log add | `play([['create_metric', 'Water'], ['log', 'Water', '2026-12-07', 'add', 1], ['log', 'Water', '2026-12-07', 'add', 1], ['log', 'Water', '2026-12-07', 'add', 2]])` | `['Water', {'value': 1.0, 'entries': 1}, {'value': 2.0, 'entries': 1}, {'value': 4.0, 'entries': 1}]` |
| Log set replaces | `play([['create_metric', 'Weight', 'number', 'last'], ['log', 'Weight', '2026-12-07', 'set', 80.5], ['log', 'Weight', '2026-12-07', 'set', 80.1], ['entries']])` | `['Weight', {'value': 80.5, 'entries': 1}, {'value': 80.1, 'entries': 1}, [[1, 'Weight', '2026-12-07', '', 80.1]]]` |
| Timed entries and aggregates | `play([['create_metric', 'Mood', 'number', 'avg'], ['create_metric', 'Pulse', 'number', 'last'], ['add_entry', 'Mood', '2026-12-07', 6, '07:00'], ['add_entry', 'Mood', '2026-12-07', 9, '12:00'], ['add_entry', 'Mood', '2026-12-07', 7, '20:00'], ['add_entry', 'Pulse', '2026-12-07', 61, '20:00'], ['add_entry', 'Pulse', '2026-12-07', 58, '07:00'], ['day_value', 'Mood', '2026-12-07'], ['day_value', 'Pulse', '2026-12-07']])` | `['Mood', 'Pulse', 1, 2, 3, 4, 5, {'value': 7.33, 'entries': 3}, {'value': 61.0, 'entries': 2}]` |
| Paging and filters | `play([['create_metric', 'Water'], ['create_metric', 'Steps'], ['add_entry', 'Water', '2026-12-05', 3], ['add_entry', 'Water', '2026-12-06', 2], ['add_entry', 'Steps', '2026-12-06', 9000], ['add_entry', 'Water', '2026-12-07', 4], ['entries', {'per_page': 2}], ['entries', {'per_page': 2, 'page': 2}], ['entries', {'metric': 'Water', 'start': '2026-12-06'}]])` | `['Water', 'Steps', 1, 2, 3, 4, [[4, 'Water', '2026-12-07', '', 4.0], [3, 'Steps', '2026-12-06', '', 9000.0]], [[2, 'Water', '2026-12-06', '', 2.0], [1, 'Water', '2026-12-05', '', 3.0]], [[4, 'Water', '2026-12-07', '', 4.0], [2, 'Water', '2026-12-06', '', 2.0]]]` |
| Delete an entry | `play([['create_metric', 'Water'], ['add_entry', 'Water', '2026-12-07', 3], ['delete_entry', 1], ['delete_entry', 1], ['entries']])` | `['Water', 1, True, False, []]` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Undo down to zero | `play([['create_metric', 'Water'], ['log', 'Water', '2026-12-07', 'add', 1], ['log', 'Water', '2026-12-07', 'add', -1], ['entries']])` | `['Water', {'value': 1.0, 'entries': 1}, {'value': None, 'entries': 0}, []]` |
| Set None deletes | `play([['create_metric', 'Weight', 'number', 'last'], ['log', 'Weight', '2026-12-07', 'set', 80], ['log', 'Weight', '2026-12-07', 'set', None]])` | `['Weight', {'value': 80.0, 'entries': 1}, {'value': None, 'entries': 0}]` |
| Upgrading an old database | `play([['list_metrics'], ['set_up'], ['list_metrics']], True)` | `[[['Water', 'count', 'sum'], ['Weight', 'number', 'sum']], None, [['Water', 'count', 'sum'], ['Weight', 'number', 'sum']]]` |
| A day with nothing logged | `play([['create_metric', 'Water'], ['day_value', 'Water', '2026-12-07'], ['entries']])` | `['Water', {'value': None, 'entries': 0}, []]` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Unknown metric | `play([['log', 'Nope', '2026-12-07', 'add', 1], ['day_value', 'Nope', '2026-12-07'], ['add_entry', 'Nope', '2026-12-07', 1]])` | `[{'error': 'LookupError'}, {'error': 'LookupError'}, {'error': 'LookupError'}]` |
| Bad kind, aggregate, mode and duplicate | `play([['create_metric', 'Water', 'liquid'], ['create_metric', 'Water', 'count', 'median'], ['create_metric', 'Water'], ['create_metric', 'Water'], ['log', 'Water', '2026-12-07', 'double', 1], ['log', 'Water', '2026-12-07', 'add', None], ['create_metric', '  ']])` | `[{'error': 'ValueError'}, {'error': 'ValueError'}, 'Water', {'error': 'ValueError'}, {'error': 'ValueError'}, {'error': 'ValueError'}, {'error': 'ValueError'}]` |
| A clashing entry and page 0 | `play([['create_metric', 'Water'], ['add_entry', 'Water', '2026-12-07', 1, '09:00'], ['add_entry', 'Water', '2026-12-07', 2, '09:00'], ['entries', {'page': 0}], ['entries']])` | `['Water', 1, {'error': 'ValueError'}, {'error': 'ValueError'}, [[1, 'Water', '2026-12-07', '09:00', 1.0]]]` |
