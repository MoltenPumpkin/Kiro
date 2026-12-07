# Examples: 025 Sock Drawer Sorting

Each case calls one function from `socks.py`. The outputs must stay exactly the same through your refactor, including the order of keys.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Group by color | `group_by_color([{'name': 'ruby', 'color': 'red', 'size': 'M'}, {'name': 'sky', 'color': 'blue', 'size': 'L'}, {'name': 'rose', 'color': 'red', 'size': 'S'}])` | `{'red': ['ruby', 'rose'], 'blue': ['sky']}` |
| Count by size | `count_by_size([{'name': 'a', 'color': 'red', 'size': 'M'}, {'name': 'b', 'color': 'blue', 'size': 'L'}, {'name': 'c', 'color': 'red', 'size': 'M'}, {'name': 'd', 'color': 'green', 'size': 'S'}])` | `{'M': 2, 'L': 1, 'S': 1}` |
| Lonely colors | `lonely_colors([{'name': 'a', 'color': 'red', 'size': 'M'}, {'name': 'b', 'color': 'blue', 'size': 'L'}, {'name': 'c', 'color': 'red', 'size': 'M'}, {'name': 'd', 'color': 'green', 'size': 'S'}, {'name': 'e', 'color': 'blue', 'size': 'S'}, {'name': 'f', 'color': 'blue', 'size': 'S'}])` | `['blue', 'green']` |
| Entries by day | `entries_by_day([{'date': '2026-12-02', 'value': 1}, {'date': '2026-12-01', 'value': 2.5}, {'date': '2026-12-02', 'value': 3}])` | `{'2026-12-02': [1, 3], '2026-12-01': [2.5]}` |
| Daily totals | `daily_totals([{'date': '2026-12-02', 'value': 1}, {'date': '2026-12-01', 'value': 2.5}, {'date': '2026-12-02', 'value': 3}])` | `{'2026-12-02': 4, '2026-12-01': 2.5}` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| An empty drawer | `count_by_size([])` | `{}` |
| Every color paired | `lonely_colors([{'name': 'a', 'color': 'red', 'size': 'M'}, {'name': 'b', 'color': 'red', 'size': 'M'}])` | `[]` |
| A day with only a missing value | `daily_totals([{'date': '2026-12-01', 'value': None}])` | `{'2026-12-01': 0}` |
| Missing values are kept when grouping | `entries_by_day([{'date': '2026-12-01', 'value': None}, {'date': '2026-12-01', 'value': 4}])` | `{'2026-12-01': [None, 4]}` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| A sock without a color | `group_by_color([{'name': 'mystery', 'size': 'M'}])` | raises `KeyError` |
| An entry without a date | `daily_totals([{'value': 3}])` | raises `KeyError` |
