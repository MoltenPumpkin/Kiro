# Examples: 055 Map, Filter, Reduce Farm

Each case imports a function from your `eggs.js` and calls it. Most use this sample log: Henrietta lays 2, 0, 3 eggs on 1-3 December; Clucky 1, 2, 1; Dot 1 on 1 December and 1 on 3 December.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| The total still works | `totalEggs([{"hen": "Henrietta", "day": "2026-12-01", "eggs": 2}, {"hen": "Clucky", "day": "2026-12-01", "eggs": 1}, {"hen": "Dot", "day": "2026-12-01", "eggs": 1}, {"hen": "Henrietta", "day": "2026-12-02", "eggs": 0}, {"hen": "Clucky", "day": "2026-12-02", "eggs": 2}, {"hen": "Henrietta", "day": "2026-12-03", "eggs": 3}, {"hen": "Clucky", "day": "2026-12-03", "eggs": 1}, {"hen": "Dot", "day": "2026-12-03", "eggs": 1}])` | `11` |
| Eggs per hen | `eggsPerHen([{"hen": "Henrietta", "day": "2026-12-01", "eggs": 2}, {"hen": "Clucky", "day": "2026-12-01", "eggs": 1}, {"hen": "Dot", "day": "2026-12-01", "eggs": 1}, {"hen": "Henrietta", "day": "2026-12-02", "eggs": 0}, {"hen": "Clucky", "day": "2026-12-02", "eggs": 2}, {"hen": "Henrietta", "day": "2026-12-03", "eggs": 3}, {"hen": "Clucky", "day": "2026-12-03", "eggs": 1}, {"hen": "Dot", "day": "2026-12-03", "eggs": 1}])` | `{"Henrietta": 5, "Clucky": 4, "Dot": 2}` |
| Days Henrietta laid | `daysLaid([{"hen": "Henrietta", "day": "2026-12-01", "eggs": 2}, {"hen": "Clucky", "day": "2026-12-01", "eggs": 1}, {"hen": "Dot", "day": "2026-12-01", "eggs": 1}, {"hen": "Henrietta", "day": "2026-12-02", "eggs": 0}, {"hen": "Clucky", "day": "2026-12-02", "eggs": 2}, {"hen": "Henrietta", "day": "2026-12-03", "eggs": 3}, {"hen": "Clucky", "day": "2026-12-03", "eggs": 1}, {"hen": "Dot", "day": "2026-12-03", "eggs": 1}], "Henrietta")` | `["2026-12-01", "2026-12-03"]` |
| Dot's first record | `firstRecord([{"hen": "Henrietta", "day": "2026-12-01", "eggs": 2}, {"hen": "Clucky", "day": "2026-12-01", "eggs": 1}, {"hen": "Dot", "day": "2026-12-01", "eggs": 1}, {"hen": "Henrietta", "day": "2026-12-02", "eggs": 0}, {"hen": "Clucky", "day": "2026-12-02", "eggs": 2}, {"hen": "Henrietta", "day": "2026-12-03", "eggs": 3}, {"hen": "Clucky", "day": "2026-12-03", "eggs": 1}, {"hen": "Dot", "day": "2026-12-03", "eggs": 1}], "Dot")` | `{"hen": "Dot", "day": "2026-12-01", "eggs": 1}` |
| Best hen of 1-2 December | `bestHen([{"hen": "Henrietta", "day": "2026-12-01", "eggs": 2}, {"hen": "Clucky", "day": "2026-12-01", "eggs": 1}, {"hen": "Dot", "day": "2026-12-01", "eggs": 1}, {"hen": "Henrietta", "day": "2026-12-02", "eggs": 0}, {"hen": "Clucky", "day": "2026-12-02", "eggs": 2}, {"hen": "Henrietta", "day": "2026-12-03", "eggs": 3}, {"hen": "Clucky", "day": "2026-12-03", "eggs": 1}, {"hen": "Dot", "day": "2026-12-03", "eggs": 1}], ["2026-12-01", "2026-12-02"])` | `"Clucky"` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| An empty log | `eggsPerHen([])` | `{}` |
| A tie goes to A-Z | `bestHen([{"hen": "Mabel", "day": "2026-12-01", "eggs": 2}, {"hen": "Ada", "day": "2026-12-01", "eggs": 2}], ["2026-12-01"])` | `"Ada"` |
| Two records on one day count once | `daysLaid([{"hen": "Dot", "day": "2026-12-02", "eggs": 1}, {"hen": "Dot", "day": "2026-12-01", "eggs": 1}, {"hen": "Dot", "day": "2026-12-02", "eggs": 1}], "Dot")` | `["2026-12-01", "2026-12-02"]` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| A hen that isn't there | `firstRecord([{"hen": "Dot", "day": "2026-12-01", "eggs": 1}], "Zelda")` | `null` |
| Nobody laid that week | `bestHen([{"hen": "Dot", "day": "2026-12-01", "eggs": 0}], ["2026-12-01"])` | `null` |
| Best hen with no log | `bestHen([], ["2026-12-01"])` | `null` |
