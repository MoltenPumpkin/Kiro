# Examples: 024 Class Act Metrics

Each case creates a `Metric` from a dictionary of arguments and calls one method, using `tests/probe.py`: `ask(metric, method, value)` or `describe(metric)` (which is `str(...)`).

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Format a number with a unit | `ask({'name': 'water', 'kind': 'number', 'unit': 'L', 'goal': 2}, 'format', 1.5)` | `'1.5 L'` |
| Format a count | `ask({'name': 'push-ups', 'kind': 'count'}, 'format', 12)` | `'12'` |
| Format yes | `ask({'name': 'meditated', 'kind': 'boolean'}, 'format', 1)` | `'Yes'` |
| Progress | `ask({'name': 'water', 'kind': 'number', 'unit': 'L', 'goal': 2}, 'progress', 1.5)` | `0.75` |
| Goal met | `ask({'name': 'steps', 'kind': 'count', 'goal': 8000}, 'met_goal', 9000)` | `True` |
| Describe a metric | `describe({'name': '  Water ', 'kind': 'number', 'unit': 'L', 'goal': 2})` | `'water (number, L, goal 2)'` |
| Describe without unit or goal | `describe({'name': 'push-ups', 'kind': 'count'})` | `'push-ups (count)'` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| No value | `ask({'name': 'water', 'kind': 'number', 'unit': 'L'}, 'format', None)` | `'-'` |
| Progress past the goal stops at 1 | `ask({'name': 'water', 'kind': 'number', 'goal': 2}, 'progress', 5)` | `1` |
| Exactly on goal | `ask({'name': 'steps', 'kind': 'count', 'goal': 8000}, 'met_goal', 8000)` | `True` |
| Yes/no ignores the goal | `ask({'name': 'meditated', 'kind': 'boolean', 'goal': 5}, 'met_goal', 1)` | `True` |
| No goal, no progress | `ask({'name': 'mood'}, 'progress', 3)` | `None` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| A blank name | `describe({'name': '  '})` | raises `ValueError` |
| An unknown kind | `describe({'name': 'sleep', 'kind': 'hours'})` | raises `ValueError` |
| A negative goal | `describe({'name': 'sleep', 'goal': -8})` | raises `ValueError` |
