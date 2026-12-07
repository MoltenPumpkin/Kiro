# 011 · While the Kettle Boils

**Unit 2: Programs that remember** · Assignment 11 of 100 · Type: **Extend** · Time: about 30 minutes

## Mission

The Tea Desk takes orders all day long. Its program keeps asking for the
next command until someone types `quit`. It can already take, list and serve
orders. Add an `undo`, a `count`, a kettle countdown, and a warning about
forgotten orders at closing time.

## What you'll learn

- **`while` loops**: repeating as long as something is true, or forever
  until you `break`.
- `break` (leave the loop) and `continue` (skip to the next round).
- Splitting a typed command into words with `.split()`.

## Why it matters

Programs that wait for you all work this way. Kiro's server (`server.py`)
is a loop that waits for the next request from your browser and answers it,
over and over, until you press Ctrl+C. Your command desk is the same idea,
reading from the keyboard instead of the network.

## The concept

A `for` loop runs once per item. A **`while` loop** runs **as long as its
condition is `True`**:

```python
fuel = 3
while fuel > 0:
    print("Vroom! Fuel left:", fuel)
    fuel -= 1                 # without this, the loop would never end
print("Out of fuel.")
```

`while True:` loops **forever**, so it needs a `break` to stop:

```python
while True:
    word = input("Say something (or bye): ")
    if word == "bye":
        break                 # jump out of the loop
    if word == "":
        continue              # skip the rest, ask again
    print("You said", word)
```

A loop that never stops is an **infinite loop**. If that happens, press
**Ctrl+C** in the terminal to stop the program.

`.split(" ", 1)` cuts a string at the first space into a list of at most 2
parts: `"order green tea".split(" ", 1)` gives `["order", "green tea"]`,
and `"list".split(" ", 1)` gives `["list"]`.

## Your tasks

Run `starter/kettle.py` and try `order mint`, `list`, `serve`, `quit`. Then
extend it:

1. **`undo`**: remove the most recent order and print
   `Cancelled NAME.`, or `Nothing to undo.` if there are no orders.
2. **`count`**: print `N orders waiting` (but `1 order waiting` for one).
3. **`boil N`**: count down with a `while` loop, printing `N...` on its own
   line for each second down to 1, then `Whistle!`. If `N` isn't a whole
   number, print `Boil for how many seconds?`; if it's above 10, print
   `That's too long! Max 10.`
4. **Closing warning**: on `quit`, if orders are still waiting, first print
   `Warning: N orders were never served.` (or `1 order was` for one).

## Done when

All 12 cases in `examples/EXAMPLES.md` pass. Three of them:

| You type | New output |
|----------|------------|
| `order mint`, `undo`, `quit` | `Ordered mint.` / `Cancelled mint.` / `Desk closed.` |
| `boil 3`, `quit` | `3...` / `2...` / `1...` / `Whistle!` |
| `boil 99`, `quit` | `That's too long! Max 10.` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Make `serve` take an optional number, `serve 2`, which serves the second
order in the queue instead of the first.

## Reflect

- What would happen in your countdown if you forgot `n -= 1`?
- Why does the desk use `while True` with `break` instead of a `for` loop?

## Hints

<details><summary>Hint 1</summary>

`orders.pop()` removes and gives back the *last* order; `orders.pop(0)`
(used by `serve`) takes the *first*.

</details>

<details><summary>Hint 2</summary>

For `boil`, check `words[1].isdigit()` first (and that there is a
`words[1]`), then `n = int(words[1])` and `while n > 0:`.

</details>

<details><summary>Hint 3</summary>

Plurals: `word = "order" if count == 1 else "orders"` picks one of two
values in a single line. (This is called a *conditional expression*.)

</details>
