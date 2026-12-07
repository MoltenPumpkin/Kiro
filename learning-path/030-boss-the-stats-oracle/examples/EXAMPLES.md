# Examples: 030 Boss: The Stats Oracle

Each case calls `overview(entries, metric, start, end, today)` from `oracle.py` and compares the whole dictionary it returns.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A week of water (sum, goal 2) | `overview([{'date': '2026-12-01', 'value': 1.5}, {'date': '2026-12-02', 'value': 2}, {'date': '2026-12-02', 'value': 1}, {'date': '2026-12-03', 'value': 1}, {'date': '2026-12-05', 'value': 2}, {'date': '2026-12-06', 'value': 2.5}, {'date': '2026-12-06', 'value': 0.5}], {'kind': 'number', 'aggregate': 'sum', 'goal': 2}, '2026-12-01', '2026-12-07', '2026-12-07')` | `{'days': {'2026-12-01': 1.5, '2026-12-02': 3, '2026-12-03': 1, '2026-12-05': 2, '2026-12-06': 3.0}, 'total': 10.5, 'average': 2.1, 'best': 3, 'lowest': 1, 'done_days': 5, 'goal_days': 3, 'current_streak': 2, 'longest_streak': 3, 'latest': {'date': '2026-12-06', 'value': 3.0}}` |
| Mood (average of the day, no goal) | `overview([{'date': '2026-12-05', 'value': 3}, {'date': '2026-12-05', 'value': 5}, {'date': '2026-12-06', 'value': 2}, {'date': '2026-12-07', 'value': 4}], {'kind': 'number', 'aggregate': 'avg', 'goal': None}, '2026-12-01', '2026-12-07', '2026-12-07')` | `{'days': {'2026-12-05': 4.0, '2026-12-06': 2.0, '2026-12-07': 4.0}, 'total': 10.0, 'average': 3.33, 'best': 4.0, 'lowest': 2.0, 'done_days': 3, 'goal_days': 0, 'current_streak': 3, 'longest_streak': 3, 'latest': {'date': '2026-12-07', 'value': 4.0}}` |
| Yes/no meditation | `overview([{'date': '2026-12-04', 'value': 1}, {'date': '2026-12-05', 'value': 1}, {'date': '2026-12-06', 'value': 0}, {'date': '2026-12-07', 'value': 1}], {'kind': 'boolean', 'aggregate': 'max', 'goal': None}, '2026-12-01', '2026-12-07', '2026-12-07')` | `{'days': {'2026-12-04': 1, '2026-12-05': 1, '2026-12-06': 0, '2026-12-07': 1}, 'total': 3, 'average': 0.75, 'best': 1, 'lowest': 0, 'done_days': 3, 'goal_days': 0, 'current_streak': 1, 'longest_streak': 2, 'latest': {'date': '2026-12-07', 'value': 1}}` |
| Push-up counts with the best of each day | `overview([{'date': '2026-12-06', 'value': 20}, {'date': '2026-12-06', 'value': 35}, {'date': '2026-12-07', 'value': 30}], {'kind': 'count', 'aggregate': 'max', 'goal': 30}, '2026-12-01', '2026-12-07', '2026-12-07')` | `{'days': {'2026-12-06': 35, '2026-12-07': 30}, 'total': 65, 'average': 32.5, 'best': 35, 'lowest': 30, 'done_days': 2, 'goal_days': 2, 'current_streak': 2, 'longest_streak': 2, 'latest': {'date': '2026-12-07', 'value': 30}}` |
| Streaks reach back before the range | `overview([{'date': '2026-11-28', 'value': 1}, {'date': '2026-11-29', 'value': 1}, {'date': '2026-11-30', 'value': 1}, {'date': '2026-12-01', 'value': 1}], {'kind': 'count', 'aggregate': 'sum', 'goal': None}, '2026-12-01', '2026-12-31', '2026-12-01')` | `{'days': {'2026-12-01': 1}, 'total': 1, 'average': 1.0, 'best': 1, 'lowest': 1, 'done_days': 1, 'goal_days': 0, 'current_streak': 4, 'longest_streak': 4, 'latest': {'date': '2026-12-01', 'value': 1}}` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| No entries at all | `overview([], {'kind': 'number', 'aggregate': 'sum', 'goal': 2}, '2026-12-01', '2026-12-07', '2026-12-07')` | `{'days': {}, 'total': 0, 'average': None, 'best': None, 'lowest': None, 'done_days': 0, 'goal_days': 0, 'current_streak': 0, 'longest_streak': 0, 'latest': None}` |
| Entries without values | `overview([{'date': '2026-12-06', 'value': None}, {'date': '2026-12-07', 'value': None}], {'kind': 'number', 'aggregate': 'sum', 'goal': None}, '2026-12-01', '2026-12-07', '2026-12-07')` | `{'days': {}, 'total': 0, 'average': None, 'best': None, 'lowest': None, 'done_days': 0, 'goal_days': 0, 'current_streak': 0, 'longest_streak': 0, 'latest': None}` |
| Counting entries, even without values | `overview([{'date': '2026-12-07', 'value': None}, {'date': '2026-12-07', 'value': None}], {'kind': 'count', 'aggregate': 'count', 'goal': 2}, '2026-12-01', '2026-12-07', '2026-12-07')` | `{'days': {'2026-12-07': 2}, 'total': 2, 'average': 2.0, 'best': 2, 'lowest': 2, 'done_days': 1, 'goal_days': 1, 'current_streak': 1, 'longest_streak': 1, 'latest': {'date': '2026-12-07', 'value': 2}}` |
| Latest stops at the end of the range | `overview([{'date': '2026-11-10', 'value': 70.5}, {'date': '2026-12-20', 'value': 69}], {'kind': 'number', 'aggregate': 'last', 'goal': None}, '2026-11-01', '2026-11-30', '2026-12-20')` | `{'days': {'2026-11-10': 70.5}, 'total': 70.5, 'average': 70.5, 'best': 70.5, 'lowest': 70.5, 'done_days': 1, 'goal_days': 0, 'current_streak': 1, 'longest_streak': 1, 'latest': {'date': '2026-11-10', 'value': 70.5}}` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Today isn't a date | `overview([{'date': '2026-12-07', 'value': 1}], {'kind': 'number', 'aggregate': 'sum', 'goal': None}, '2026-12-01', '2026-12-07', 'someday')` | raises `ValueError` |
| A metric without an aggregate | `overview([{'date': '2026-12-07', 'value': 1}], {'kind': 'number', 'goal': None}, '2026-12-01', '2026-12-07', '2026-12-07')` | raises `KeyError` |
