# Examples: 022 The Function Vending Machine

Each case calls `combine(values, how)` from `vending.py`.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Sum | `combine([1, 2, 3], 'sum')` | `6` |
| Average | `combine([1, 2], 'average')` | `1.5` |
| Max | `combine([4, 9, 2], 'max')` | `9` |
| Latest | `combine([5, 3, 8, 2], 'latest')` | `2` |
| Count | `combine([1, None, 2], 'count')` | `3` |
| Sum is the default | `combine([2.5, 0.5])` | `3.0` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Nothing to sum | `combine([], 'sum')` | `None` |
| Only missing values | `combine([None, None], 'average')` | `None` |
| Counting nothing | `combine([], 'count')` | `0` |
| Latest skips a missing last value | `combine([7, 9, None], 'latest')` | `9` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| An unknown button | `combine([1, 2], 'median')` | raises `ValueError` |
| Buttons are case-sensitive | `combine([1, 2], 'SUM')` | raises `ValueError` |
| An unknown button with no values | `combine([], 'mode')` | raises `ValueError` |
