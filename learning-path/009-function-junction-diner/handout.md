# 009 · Function Junction Diner

**Unit 1: First steps in Python** · Assignment 9 of 100 · Type: **Build** · Time: about 35 minutes

## Mission

The Function Junction Diner is drowning in orders, and the cook keeps doing
the same sums by hand. Build a set of small, reusable **functions** that
price items, total orders, print receipt lines and add a tip.

## What you'll learn

- Defining **functions** with `def`, **parameters** and `return`.
- **Calling** functions, and functions that call other functions.
- **Default** parameter values (`percent=15`).
- The difference between **returning** a value and **printing** it.

## Why it matters

Kiro is built almost entirely from small functions: `parse_date`,
`format_value`, `combine`, `overview`. Each does one job, has a clear name,
and is reused all over. For example, `backend/store.py` has a function that
turns a day's entries into one number, and every part of Kiro that needs a
daily value calls it instead of repeating the logic.

## The concept

A **function** is a named, reusable block of code. You **define** it once
with `def`, then **call** it as often as you like:

```python
def area(width, height):
    """Return the area of a rectangle."""
    return width * height

print(area(3, 4))       # 12
big = area(10, 20)      # 200, stored for later
```

- `width` and `height` are **parameters**: names for the values passed in.
- `3` and `4` are **arguments**: the actual values in a call.
- `return` sends a value back to the caller and ends the function. A
  function with no `return` gives back `None` ("nothing").
- The text in triple quotes is a **docstring**: a description of the
  function for humans.

A parameter can have a **default**, used when the caller leaves it out:

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

greet("Sam")            # 'Hello, Sam!'
greet("Sam", "Howdy")   # 'Howdy, Sam!'
```

**Return, don't print.** A function that returns its answer can be used
anywhere: in a sum, in another function, in a test. A function that only
prints can't.

## Your tasks

Fill in the five functions in `starter/diner.py`. Each has a docstring that
says exactly what to do. Use the `MENU` dictionary for prices.

1. `price_of(item)`: the price of one item; spaces and capitals in the name
   don't matter. Unknown items cost `0.0`.
2. `line_total(item, qty)`: price times quantity, rounded to 2 decimal
   places. A negative quantity gives `0.0`.
3. `receipt_line(item, qty)`: a line like `2 x pancakes     13.00`.
4. `order_total(order)`: the total of an order dictionary such as
   `{"coffee": 2, "toast": 1}`, rounded to 2 decimal places.
5. `with_tip(amount, percent=15)`: the amount plus a tip.

`starter/run_diner.py` uses your functions to print a sample receipt; run it
to see them working together. (It uses `import`, which assignment 12
explains.)

## Done when

All 13 cases in `examples/EXAMPLES.md` pass. Three of them:

| Call | Result |
|------|--------|
| `line_total("pancakes", 2)` | `13.0` |
| `receipt_line("Coffee ", 3)` | `'3 x coffee        7.50'` |
| `with_tip(20.0)` | `23.0` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Write `cheapest(order)`, which returns the name of the cheapest item in an
order. Call it from `run_diner.py`.

## Reflect

- `receipt_line` calls `line_total`, which calls `price_of`. What's the
  advantage of chaining small functions over one big one?
- What does a function give back if you forget the `return`?

## Hints

<details><summary>Hint 1</summary>

`price_of` cleans the name with `.strip().lower()`, then uses
`MENU.get(name, 0.0)`.

</details>

<details><summary>Hint 2</summary>

The receipt line is
`f"{qty} x {name:<10}{line_total(item, qty):>8.2f}"`, with `name` cleaned the
same way as in `price_of`. For an unknown item it's
`f"{qty} x {name:<10} (not on the menu)"`.

</details>

<details><summary>Hint 3</summary>

`order_total` loops over the dictionary's keys:
`for item in order:` and adds `line_total(item, order[item])`.

</details>
