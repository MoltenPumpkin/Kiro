# Examples: 071 Calendar Quilt

Some cases call a function from `src/quilt.js`; the rest mount `YearQuilt.vue` with a `year` (and sometimes `weekStart`: 0 for Sunday, 1 for Monday). `style SELECTOR grid-column` reads an element's inline grid position.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| New Year's week | `startOfWeek("2026-01-01")` | `"2025-12-28"` |
| New Year's week, from Monday | `startOfWeek("2026-01-01", 1)` | `"2025-12-29"` |
| Twelve month labels | `monthLabels(2026)` | `[{"text": "Jan", "column": 1}, {"text": "Feb", "column": 6}, {"text": "Mar", "column": 10}, {"text": "Apr", "column": 14}, {"text": "May", "column": 18}, {"text": "Jun", "column": 23}, {"text": "Jul", "column": 27}, {"text": "Aug", "column": 31}, {"text": "Sep", "column": 36}, {"text": "Oct", "column": 40}, {"text": "Nov", "column": 45}, {"text": "Dec", "column": 49}]` |

### The whole of 2026

Steps, and what each check found:

```text
mount src/components/YearQuilt.vue with props {"year": 2026}
count .week   ->   53
count .day[data-date]   ->   365
attr .day[data-date] data-date   ->   "2026-01-01"
count .week:first-child .blank   ->   4
count .week:last-child .blank   ->   2
```

### Labels on the grid

Steps, and what each check found:

```text
mount src/components/YearQuilt.vue with props {"year": 2026}
texts .months span   ->   ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
style .months span:nth-child(2) grid-column   ->   "6"
style .months span:nth-child(12) grid-column   ->   "49"
texts .weekdays span   ->   ["Mon", "Wed", "Fri"]
style .weekdays span grid-row   ->   "2"
```

## Edge cases

| Case | Call | Result |
|------|------|--------|
| A Sunday is its own week's start | `startOfWeek("2026-03-01")` | `"2026-03-01"` |
| A Sunday when weeks start on Monday | `startOfWeek("2026-03-01", 1)` | `"2026-02-23"` |

### A leap year

Steps, and what each check found:

```text
mount src/components/YearQuilt.vue with props {"year": 2028}
count .day[data-date]   ->   366
count .week   ->   54
exists .day[data-date='2028-02-29']   ->   true
```

### Weeks from Monday

Steps, and what each check found:

```text
mount src/components/YearQuilt.vue with props {"year": 2026, "weekStart": 1}
count .week:first-child .blank   ->   3
texts .weekdays span   ->   ["Tue", "Thu", "Sat"]
style .months span grid-column   ->   "1"
```

### A year starting on Sunday

Steps, and what each check found:

```text
mount src/components/YearQuilt.vue with props {"year": 2023}
count .week:first-child .blank   ->   0
count .week   ->   53
count .week:last-child .blank   ->   6
```

## Invalid input

| Case | Call | Result |
|------|------|--------|
| A date that doesn't exist | `startOfWeek("2026-02-30")` | raises `RangeError` |
| A year that's too short | `weekColumns(99)` | raises `RangeError` |
