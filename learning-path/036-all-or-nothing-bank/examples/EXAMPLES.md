# Examples: 036 All or Nothing Bank

Each case calls `play(steps)` from `tests/probe.py` on a fresh database (see assignment 31). Look at the balances *after* a failed step: nothing may have moved.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Open two accounts | `play([['open_account', 'Ada', 50], ['open_account', 'Bo', 10], ['balances']])` | `[50, 10, [['Ada', 50], ['Bo', 10]]]` |
| A transfer | `play([['open_account', 'Ada', 50], ['open_account', 'Bo', 10], ['transfer', 'Ada', 'Bo', 30], ['balances']])` | `[50, 10, [20, 40], [['Ada', 20], ['Bo', 40]]]` |
| Paying bills | `play([['open_account', 'Ada', 50], ['pay_bills', 'Ada', [10, 15, 5]]])` | `[50, 20]` |
| Two transfers back and forth | `play([['open_account', 'Ada', 50], ['open_account', 'Bo', 10], ['transfer', 'Ada', 'Bo', 5], ['transfer', 'Bo', 'Ada', 15]])` | `[50, 10, [45, 15], [0, 60]]` |
| Looking up a balance | `play([['open_account', 'Cy'], ['balance', 'Cy'], ['balance', 'Nobody']])` | `[0, 0, {'error': 'LookupError'}]` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Transfer everything | `play([['open_account', 'Ada', 50], ['open_account', 'Bo', 0], ['transfer', 'Ada', 'Bo', 50]])` | `[50, 0, [0, 50]]` |
| No bills to pay | `play([['open_account', 'Ada', 50], ['pay_bills', 'Ada', []]])` | `[50, 50]` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Not enough money | `play([['open_account', 'Ada', 50], ['open_account', 'Bo', 10], ['transfer', 'Bo', 'Ada', 11], ['balances']])` | `[50, 10, {'error': 'ValueError'}, [['Ada', 50], ['Bo', 10]]]` |
| Transfer to an unknown account | `play([['open_account', 'Ada', 50], ['open_account', 'Bo', 10], ['transfer', 'Ada', 'Nobody', 30], ['balances']])` | `[50, 10, {'error': 'LookupError'}, [['Ada', 50], ['Bo', 10]]]` |
| A bill too many | `play([['open_account', 'Ada', 50], ['pay_bills', 'Ada', [20, 20, 20]], ['balances']])` | `[50, {'error': 'ValueError'}, [['Ada', 50]]]` |
| A negative transfer | `play([['open_account', 'Ada', 50], ['open_account', 'Bo', 10], ['transfer', 'Ada', 'Bo', -5], ['balances']])` | `[50, 10, {'error': 'ValueError'}, [['Ada', 50], ['Bo', 10]]]` |
