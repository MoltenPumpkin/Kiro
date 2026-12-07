# 002 · Water Bottle Math

**Unit 1: First steps in Python** · Assignment 2 of 100 · Type: **Build** · Time: about 20 minutes

## Mission

Your goal is 2 liters of water today, and you carry a 500 ml bottle. How
much is left to drink, and how many bottle refills is that? Teach Python to
work it out, so Hammy never has to do mental math again.

## What you'll learn

- **Variables**: names that hold values.
- **Numbers**: whole numbers (`int`) and decimals (`float`).
- **Arithmetic**: `+ - * /`, plus `//` (whole division) and `%` (remainder).
- Two built-in helpers: `round()` and `max()`.

## Why it matters

Kiro measures things: milliliters, kilometers, hours of sleep. Every total,
average and "percent of goal" in Kiro is arithmetic on variables. For
example, the progress bar on Kiro's Today page works out
`value / goal * 100` (in `web/js/views/TodayView.js`), exactly the kind of
sum you'll write here.

## The concept

A **variable** is a name for a value. You create one with `=`:

```python
slices = 17
```

Read `=` as "now holds", not "equals": `slices` now holds `17`. Writing
`slices = 20` later replaces the value.

Python has two kinds of number you'll use most:
- `int`: a whole number, like `17` or `-3`;
- `float`: a number with a decimal point, like `2.5`.

| Operator | Meaning | `17 ? 5` gives |
|----------|---------|---------------|
| `+` `-` `*` | add, subtract, multiply | `22`, `12`, `85` |
| `/` | divide (always gives a float) | `3.4` |
| `//` | whole division: how many times 5 fits into 17 | `3` |
| `%` | remainder: what's left after that | `2` |

Two **built-in functions** (helpers that come with Python):
- `round(3.14159, 1)` gives `3.1` (rounded to 1 decimal place).
- `max(4, 9)` gives `9`, the bigger of the two.

A worked example (not this assignment's answer): sharing pizza.

```python
slices = 17
people = 5
each = slices // people        # 3 slices each
spare = slices % people        # 2 slices left over
print("Each person gets", each, "slices;", spare, "spare.")
```

`print` with commas puts a space between the parts:
`Each person gets 3 slices; 2 spare.`

Dividing by zero is impossible, so Python stops with a
**ZeroDivisionError**. A program stopping with an error is called a
**crash**.

## Your tasks

Open `starter/water.py`. The three variables at the top describe a day.
The `print` lines at the bottom are already written; they show four
variables that are all `0` for now. Fill in the TODOs:

1. `left_ml`: how much is still to drink. If you've drunk more than the
   goal, it must be `0`, not negative. (Use `max`.)
2. `full_bottles` and `extra_ml`: how many full bottles `left_ml` is, and the
   milliliters left over.
3. `percent`: how much of the goal you've drunk, as a percentage, rounded to
   1 decimal place.

Keep the three top lines in the form `name = number`. The checks change
those numbers to try other days.

## Done when

All 10 cases in `examples/EXAMPLES.md` give the right output. Three of them:

| goal_ml | drunk_ml | bottle_ml | Prints (lines 3–5) |
|---------|----------|-----------|--------------------|
| 2000 | 750 | 500 | `Still to drink: 1250 ml` / `That's 2 full bottles and 250 ml more.` / `Progress: 37.5 %` |
| 2000 | 2600 | 500 | `Still to drink: 0 ml` / `That's 0 full bottles and 0 ml more.` / `Progress: 130.0 %` |
| 2000 | 750 | 0 | crashes with `ZeroDivisionError` (you can't divide by a bottle of 0 ml) |

Run the checks from the assignment folder:

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a line that says how many glasses of 250 ml the remaining water is,
rounded **up**. (Try `-(-left_ml // 250)`, and work out why it rounds up.)

## Reflect

- Why does `/` always give a float, even for `10 / 2`?
- `max(0, ...)` stopped a negative answer. What other everyday numbers
  should never go below zero?

## Hints

<details><summary>Hint 1</summary>

`left_ml` is the goal minus what you've drunk, but never below zero:
`max(0, something)`.

</details>

<details><summary>Hint 2</summary>

Full bottles come from `//`, the leftover from `%`. Both divide `left_ml`
by `bottle_ml`.

</details>

<details><summary>Hint 3</summary>

Percentage: `drunk_ml / goal_ml * 100`, then wrap it in `round(..., 1)`.

</details>
