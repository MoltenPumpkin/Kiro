# Examples: 026 The Thermometer of Effort

Each case calls `heat_levels(values, scale, goal)` from `heat.py`. Day names are shortened to `d1`, `d2`… to keep the tables readable.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Range scale for moods (already works) | `heat_levels({'d1': 2, 'd2': 3, 'd3': 5, 'd4': None}, 'range')` | `{'d1': 1, 'd2': 2, 'd3': 4, 'd4': 0}` |
| Total scale, no goal | `heat_levels({'d1': 1, 'd2': 2, 'd3': 4}, 'total')` | `{'d1': 2, 'd2': 4, 'd3': 4}` |
| Total scale with a goal | `heat_levels({'d1': 3000, 'd2': 8000}, 'total', 10000)` | `{'d1': 2, 'd2': 4}` |
| A marathon doesn't wash out the rest | `heat_levels({'d1': 3, 'd2': 4, 'd3': 5, 'd4': 6, 'd5': 4, 'd6': 5, 'd7': 7, 'd8': 4, 'd9': 6, 'd10': 50}, 'total')` | `{'d1': 2, 'd2': 3, 'd3': 3, 'd4': 4, 'd5': 3, 'd6': 3, 'd7': 4, 'd8': 3, 'd9': 4, 'd10': 4}` |
| Presence | `heat_levels({'d1': 1, 'd2': 0, 'd3': None, 'd4': 3}, 'presence')` | `{'d1': 4, 'd2': 0, 'd3': 0, 'd4': 4}` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Every value the same | `heat_levels({'d1': 7, 'd2': 7}, 'range')` | `{'d1': 4, 'd2': 4}` |
| No values at all | `heat_levels({}, 'total')` | `{}` |
| Only zeros and gaps | `heat_levels({'d1': 0, 'd2': None}, 'total')` | `{'d1': 0, 'd2': 0}` |
| Way past the goal stays at 4 | `heat_levels({'d1': 1, 'd2': 99}, 'total', 2)` | `{'d1': 2, 'd2': 4}` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| An unknown scale | `heat_levels({'d1': 1}, 'rainbow')` | raises `ValueError` |
| Negative values count as nothing | `heat_levels({'d1': -5, 'd2': 5}, 'total')` | `{'d1': 0, 'd2': 4}` |
| A goal of 0 falls back to the percentile | `heat_levels({'d1': 2, 'd2': 4}, 'total', 0)` | `{'d1': 4, 'd2': 4}` |
