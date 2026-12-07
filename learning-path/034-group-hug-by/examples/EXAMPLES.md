# Examples: 034 Group Hug By

Each case calls `play(steps)` (or `play(steps, visits)`) from `tests/probe.py`. Without `visits`, the probe loads 10 sample visits by Ana (4), Bo (3), Cy (2) and Di (1), from 2026-11-28 to 2026-12-06.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Visits per member | `play([['visits_per_member']])` | `[[['Ana', 4], ['Bo', 3], ['Cy', 2], ['Di', 1]]]` |
| Minutes per member | `play([['minutes_per_member']])` | `[[['Ana', 255], ['Bo', 225], ['Cy', 70], ['Di', 15]]]` |
| Ana's first and last visits | `play([['first_and_last', 'Ana']])` | `[['2026-11-28', '2026-12-05']]` |
| The busiest day | `play([['busiest_day']])` | `[['2026-12-01', 3]]` |
| Regulars | `play([['regulars', 3], ['regulars', 1]])` | `[['Ana', 'Bo'], ['Ana', 'Bo', 'Cy', 'Di']]` |
| Monthly | `play([['monthly']])` | `[[['2026-11', 3, 65.0], ['2026-12', 7, 52.9]]]` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Someone who never came | `play([['first_and_last', 'Zed']])` | `[[None, None]]` |
| An empty club | `play([['visits_per_member'], ['busiest_day'], ['monthly'], ['regulars', 1]], [])` | `[[], None, [], []]` |
| A tie for the busiest day | `play([['busiest_day'], ['visits_per_member']], [['Bo', '2026-12-02', 10], ['Ana', '2026-12-02', 20], ['Ana', '2026-12-01', 30], ['Bo', '2026-12-01', 40]])` | `[['2026-12-01', 2], [['Ana', 2], ['Bo', 2]]]` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Nobody visits that often | `play([['regulars', 99]])` | `[[]]` |
| A negative minimum | `play([['regulars', -1]])` | `[['Ana', 'Bo', 'Cy', 'Di']]` |
