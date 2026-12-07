# Examples: 054 JavaScript First Steps

Most cases import a function from your `water.js` and call it. The last normal case runs `run-water.js` with Node.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| What's left | `leftMl(2000, 750)` | `1250` |
| Bottles | `bottles(1250, 500)` | `{"full": 2, "extraMl": 250}` |
| Progress | `percent(750, 2000)` | `37.5` |
| The report | `report(2000, 750, 500)` | `"Goal: 2000 ml\nDrunk so far: 750 ml\nStill to drink: 1250 ml\nThat's 2 full bottles and 250 ml more.\nProgress: 37.5 %"` |

### Running the script

Command:

```bash
node run-water.js
```

Output:

```text
Goal: 2000 ml
Drunk so far: 750 ml
Still to drink: 1250 ml
That's 2 full bottles and 250 ml more.
Progress: 37.5 %
```

## Edge cases

| Case | Call | Result |
|------|------|--------|
| More than the goal | `leftMl(2000, 2500)` | `0` |
| Nothing left to bottle | `bottles(0, 500)` | `{"full": 0, "extraMl": 0}` |
| Rounding a third | `percent(1, 3)` | `33.3` |
| Over the goal, reported | `report(1500, 1800, 330)` | `"Goal: 1500 ml\nDrunk so far: 1800 ml\nStill to drink: 0 ml\nThat's 0 full bottles and 0 ml more.\nProgress: 120 %"` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| A goal of zero | `report(0, 100, 500)` | raises `RangeError` |
| An empty bottle size | `bottles(100, 0)` | raises `RangeError` |
