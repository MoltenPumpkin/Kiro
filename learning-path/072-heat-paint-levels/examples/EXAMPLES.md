# Examples: 072 Heat Paint Levels

Some cases call a function from `src/heat.js`; the rest mount `YearQuilt.vue` for 2026 with some `days` (date to value), a `color` and sometimes a `goal`.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A long hex colour | `hexToRgb("#338ced")` | `"51 140 237"` |
| The top from the values | `scaleTop([2, 4, 6, 8, 100])` | `8` |
| The top from a goal | `scaleTop([2, 4, 6, 8, 100], 10)` | `10` |
| A middle level | `heatLevel(3, 8)` | `2` |

### Painted squares

Steps, and what each check found:

```text
mount src/components/YearQuilt.vue with props {"year": 2026, "color": "#e76624", "days": {"2026-03-02": 1, "2026-03-03": 3, "2026-03-04": 6, "2026-03-05": 8, "2026-03-06": 0}, "goal": 8}
style .quilt --rgb   ->   "231 102 36"
classes .day[data-date='2026-03-02']   ->   ["day", "l1"]
classes .day[data-date='2026-03-03']   ->   ["day", "l2"]
classes .day[data-date='2026-03-04']   ->   ["day", "l3"]
classes .day[data-date='2026-03-05']   ->   ["day", "l4"]
classes .day[data-date='2026-03-06']   ->   ["day", "l0"]
attr .day[data-date='2026-03-04'] title   ->   "2026-03-04: 6"
attr .day[data-date='2026-03-07'] title   ->   "2026-03-07: nothing"
```

### The legend

Steps, and what each check found:

```text
mount src/components/YearQuilt.vue with props {"year": 2026}
text .legend   ->   "Less More"
count .legend .swatch   ->   5
classes .legend .swatch:last-of-type   ->   ["l4", "swatch"]
```

## Edge cases

| Case | Call | Result |
|------|------|--------|
| A short hex colour | `hexToRgb("#3CE")` | `"51 204 238"` |
| Way above the top | `heatLevel(25, 8)` | `4` |
| Nothing to scale | `scaleTop([null, 0, null])` | `1` |

### One huge day doesn't wash out the rest

Steps, and what each check found:

```text
mount src/components/YearQuilt.vue with props {"year": 2026, "days": {"2026-01-05": 2, "2026-01-06": 3, "2026-01-07": 4, "2026-01-08": 50}}
classes .day[data-date='2026-01-05']   ->   ["day", "l2"]
classes .day[data-date='2026-01-07']   ->   ["day", "l4"]
classes .day[data-date='2026-01-08']   ->   ["day", "l4"]
count .day.l0   ->   361
```

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Not a colour | `hexToRgb("blue")` | raises `RangeError` |
| Seven digits | `hexToRgb("#338ced0")` | raises `RangeError` |

### Negative and missing values

Steps, and what each check found:

```text
mount src/components/YearQuilt.vue with props {"year": 2026, "days": {"2026-06-01": -4, "2026-06-02": null}}
classes .day[data-date='2026-06-01']   ->   ["day", "l0"]
classes .day[data-date='2026-06-02']   ->   ["day", "l0"]
attr .day[data-date='2026-06-02'] title   ->   "2026-06-02: nothing"
```
