# Examples: 009 Function Junction Diner

Most cases call one function from `diner.py` and compare what it returns. The last normal case runs `run_diner.py`, which uses them all together.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Price of coffee | `price_of('coffee')` | `2.5` |
| Two pancakes | `line_total('pancakes', 2)` | `13.0` |
| A receipt line | `receipt_line('waffles', 1)` | `'1 x waffles       7.00'` |
| A breakfast order | `order_total({'coffee': 2, 'toast': 1, 'pancakes': 1})` | `13.5` |
| The default tip | `with_tip(20.0)` | `23.0` |
| A generous tip | `with_tip(40.0, percent=20)` | `48.0` |

### The sample receipt

Command:

```bash
python3 run_diner.py
```

Output:

```text
FUNCTION JUNCTION DINER
2 x pancakes     13.00
2 x coffee        5.00
1 x juice         3.00
Total:             21.00
With 15% tip:      24.15
```

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Messy name | `receipt_line('Coffee ', 3)` | `'3 x coffee        7.50'` |
| An empty order | `order_total({})` | `0.0` |
| Zero of something | `line_total('juice', 0)` | `0.0` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Not on the menu | `receipt_line('pizza', 1)` | `'1 x pizza      (not on the menu)'` |
| Unknown items cost nothing | `order_total({'pizza': 3, 'coffee': 1})` | `2.5` |
| A negative quantity | `line_total('waffles', -2)` | `0.0` |
