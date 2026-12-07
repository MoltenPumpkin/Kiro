# Examples: 073 Month Grid Mishaps

Each case mounts `MonthGrid.vue` with a `year`, a `month` (1 to 12), sometimes `days` (date to value) and `weekStart` (0 Sunday, 1 Monday).

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### December 2026

Steps, and what each check found:

```text
mount src/components/MonthGrid.vue with props {"year": 2026, "month": 12}
text .title   ->   "December 2026"
texts .weekday   ->   ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
count .blank   ->   2
count .cell   ->   31
text .cell:last-child .num   ->   "31"
```

### Values in the boxes

Steps, and what each check found:

```text
mount src/components/MonthGrid.vue with props {"year": 2026, "month": 12, "days": {"2026-12-01": 2, "2026-12-07": 3.5, "2026-12-24": 12}}
texts .has-value .value   ->   ["2", "3.5", "12"]
texts .has-value .num   ->   ["1", "7", "24"]
text .cell[data-date='2026-12-02'] .value   ->   ""
```

### February 2026

Steps, and what each check found:

```text
mount src/components/MonthGrid.vue with props {"year": 2026, "month": 2}
count .blank   ->   0
count .cell   ->   28
```

### Weeks from Monday

Steps, and what each check found:

```text
mount src/components/MonthGrid.vue with props {"year": 2026, "month": 12, "weekStart": 1}
texts .weekday   ->   ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
count .blank   ->   1
```

### A zero

Steps, and what each check found:

```text
mount src/components/MonthGrid.vue with props {"year": 2026, "month": 12, "days": {"2026-12-05": 0}}
text .cell[data-date='2026-12-05'] .value   ->   "0"
classes .cell[data-date='2026-12-05']   ->   ["cell", "has-value"]
count .has-value   ->   1
```

## Edge cases

### A leap February

Steps, and what each check found:

```text
mount src/components/MonthGrid.vue with props {"year": 2028, "month": 2}
count .cell   ->   29
count .blank   ->   2
attr .cell:last-child data-date   ->   "2028-02-29"
```

### A month starting on Sunday, from Monday

Steps, and what each check found:

```text
mount src/components/MonthGrid.vue with props {"year": 2026, "month": 3, "weekStart": 1}
count .blank   ->   6
```

### January

Steps, and what each check found:

```text
mount src/components/MonthGrid.vue with props {"year": 2027, "month": 1}
text .title   ->   "January 2027"
count .blank   ->   5
count .cell   ->   31
```

### Values from another month

Steps, and what each check found:

```text
mount src/components/MonthGrid.vue with props {"year": 2026, "month": 11, "days": {"2026-12-05": 4, "2026-11-30": 1}}
texts .has-value .num   ->   ["30"]
```

## Invalid input

### Month 13

Steps, and what each check found:

```text
mount src/components/MonthGrid.vue with props {"year": 2026, "month": 13}
warnings   ->   ["Invalid prop: custom validator check failed for prop \"month\"."]
```

### A negative value

Steps, and what each check found:

```text
mount src/components/MonthGrid.vue with props {"year": 2026, "month": 12, "days": {"2026-12-09": -2}}
text .cell[data-date='2026-12-09'] .value   ->   "-2"
count .has-value   ->   1
```
