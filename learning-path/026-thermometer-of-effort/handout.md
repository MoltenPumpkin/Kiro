# 026 · The Thermometer of Effort

**Unit 3: The brain: logic and tests** · Assignment 26 of 100 · Type: **Extend** · Time: about 45 minutes

## Mission

A calendar heatmap colors each day from pale (a little) to deep (a lot).
But how much is "a lot"? The Thermometer of Effort turns raw daily values
into **heat levels 0–4**. It already handles averages, like mood. Teach it
the scale for totals, like steps (with or without a goal), and a simple
"did it or didn't" scale.

## What you'll learn

- **Scaling**: mapping numbers from one range onto another.
- **Clamping**: keeping a result between a minimum and a maximum.
- **Percentiles**: "the value 90% of days are below", which ignores one-off
  outliers.
- Rounding differences between Python's `round()` and everyday rounding.

## Why it matters

This is the exact logic behind Kiro's heatmaps: `heatScale` in
`web/js/util.js` picks one of three scales. Averages use the range between
the lowest and highest day. Totals use the goal, or else the 90th-percentile
day, so one marathon doesn't make every normal walk look pale. Yes/no
metrics are simply on or off.

## The concept

**Scaling** maps a value from one range to another. To map `v` from
`low..high` onto `1..4`:

```python
level = 1 + 3 * (v - low) / (high - low)
```

**Clamping** keeps a number inside limits: `min(4, max(1, n))` is never
below 1 or above 4.

`math.ceil` rounds **up** (`math.ceil(2.1)` is `3`). Python's `round()` uses
**banker's rounding**: halves go to the nearest *even* number, so
`round(2.5)` is `2`. For "halves go up" with positive numbers, use
`int(x + 0.5)`.

A **percentile** says what value a share of the data falls below. To get
the 90th percentile of a sorted list, take the item 90% of the way along:

```python
scores = sorted([3, 50, 4, 5, 6, 4, 5, 7, 4, 6])
scores[int((len(scores) - 1) * 0.9)]        # 7, not the outlier 50
```

## Your tasks

`starter/heat.py` takes values as `{date: value}` (a value may be `None`)
and returns `{date: level}` with the same keys, in the same order. `range`
works already.

1. `level_total(values, goal=None)`: no value or ≤ 0 → 0. Otherwise the
   "high" mark is the goal if there is one, else the 90th-percentile
   positive value (else 1), and the level is
   `ceil(4 * value / high)`, clamped to 1–4.
2. `level_presence(values)`: 4 for any value above 0, else 0.
3. Add both to `SCALES`, so `heat_levels(values, scale, goal)` can use them.
   An unknown scale raises `ValueError`.

## Done when

All 12 cases in `examples/EXAMPLES.md` pass. Three of them:

| Call | Result |
|------|--------|
| `heat_levels({"d1": 1, "d2": 2, "d3": 4}, "total")` | `{'d1': 2, 'd2': 4, 'd3': 4}` |
| `heat_levels({"d1": 3000, "d2": 8000}, "total", 10000)` | `{'d1': 2, 'd2': 4}` |
| `heat_levels({"d1": 1}, "rainbow")` | raises `ValueError` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a `legend(scale, values, goal)` function that returns the value range
each level covers, like `{1: "1-2500", 2: "2501-5000", ...}`.

## Reflect

- Why is the 90th percentile a better "high" than the maximum for totals?
- When would a goal-based scale be misleading?

## Hints

<details><summary>Hint 1</summary>

Collect the positive values first:
`positive = sorted(v for v in values.values() if v is not None and v > 0)`.

</details>

<details><summary>Hint 2</summary>

`high = goal or (positive[int((len(positive) - 1) * 0.9)] if positive else 1)`.
`goal or ...` uses the goal unless it's `None` or 0.

</details>

<details><summary>Hint 3</summary>

Build the result with a dict comprehension over `values.items()`, calling a
small inner function `level(v)` for each value.

</details>
