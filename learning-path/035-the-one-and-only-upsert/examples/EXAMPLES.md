# Examples: 035 The One and Only Upsert

Each case calls `play(steps)` from `tests/probe.py` on a fresh database (see assignment 31).

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Award, then a duplicate | `play([['award', '2026-12-07', 'gold'], ['award', '2026-12-07', 'gold'], ['shelf']])` | `[1, {'error': 'IntegrityError'}, [['2026-12-07', 'gold', 1]]]` |
| Set replaces | `play([['set_count', '2026-12-07', 'gold', 3], ['set_count', '2026-12-07', 'gold', 5], ['shelf']])` | `[3, 5, [['2026-12-07', 'gold', 5]]]` |
| Add to | `play([['add_to', '2026-12-07', 'gold'], ['add_to', '2026-12-07', 'gold', 2], ['shelf']])` | `[1, 3, [['2026-12-07', 'gold', 3]]]` |
| Different kinds and days are separate | `play([['add_to', '2026-12-07', 'gold'], ['add_to', '2026-12-07', 'silver', 4], ['add_to', '2026-12-06', 'gold', 2], ['shelf']])` | `[1, 4, 2, [['2026-12-06', 'gold', 2], ['2026-12-07', 'gold', 1], ['2026-12-07', 'silver', 4]]]` |
| Add to an awarded trophy | `play([['award', '2026-12-07', 'bronze'], ['add_to', '2026-12-07', 'bronze', 2], ['count_of', '2026-12-07', 'bronze']])` | `[1, 3, 3]` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Set to zero keeps the spot | `play([['add_to', '2026-12-07', 'gold', 2], ['set_count', '2026-12-07', 'gold', 0], ['shelf']])` | `[2, 0, [['2026-12-07', 'gold', 0]]]` |
| Adding a negative amount | `play([['set_count', '2026-12-07', 'gold', 5], ['add_to', '2026-12-07', 'gold', -2]])` | `[5, 3]` |
| No spot yet | `play([['count_of', '2026-12-07', 'gold'], ['shelf']])` | `[None, []]` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Setting a negative count | `play([['set_count', '2026-12-07', 'gold', -1], ['shelf']])` | `[{'error': 'ValueError'}, []]` |
| Taking away more than there is | `play([['add_to', '2026-12-07', 'gold', 3], ['add_to', '2026-12-07', 'gold', -5], ['count_of', '2026-12-07', 'gold']])` | `[3, {'error': 'ValueError'}, 3]` |
| Taking away from nothing | `play([['add_to', '2026-12-07', 'gold', -1], ['shelf']])` | `[{'error': 'ValueError'}, []]` |
