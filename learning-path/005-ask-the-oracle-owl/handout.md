# 005 · Ask the Oracle Owl

**Unit 1: First steps in Python** · Assignment 5 of 100 · Type: **Build** · Time: about 30 minutes

## Mission

Deep in the forest lives the Oracle Owl. Tell it how long you slept and how
much coffee you drank, and it pronounces your energy for the day. Build the
owl: the first program in this course that **asks you questions**.

## What you'll learn

- Reading what the user types with `input()`.
- **Types**, and converting between them with `int()`, `float()` and `str()`.
- What happens when a conversion fails (a `ValueError`).

## Why it matters

Everything Kiro logs starts as text: what you type in a box on the web page,
or in the terminal. Before Kiro can add up `2.5` liters, it must turn the
text `"2.5"` into the number `2.5`. In `backend/api.py`, the incoming value
goes through `float(...)` for exactly this reason.

## The concept

`input("Question? ")` shows the question, waits for the user to type
something and press Enter, and gives back what they typed **as a string**,
always, even if they typed digits:

```python
answer = input("How many cats? ")   # user types 3
print(answer + answer)              # 33  (joining two strings!)
```

Every value has a **type**: `str` (text), `int` (whole number), `float`
(decimal number), `bool` (True/False). To do maths you **convert**:

| Code | Result |
|------|--------|
| `int("3")` | `3` |
| `float("2.5")` | `2.5` |
| `float(" 7 ")` | `7.0` (spaces around are fine) |
| `int("2.5")` | crash: `ValueError`. Not a whole number! |
| `float("lots")` | crash: `ValueError` |
| `str(3)` | `"3"` |

A cat calculator (not this assignment):

```python
cats = int(input("How many cats? "))
treats = cats * 2
print(f"Buy {treats} treats.")
```

When the checks run your program, the questions appear in the output, but
what you type does not (it comes in separately). So the output looks like
`How many cats? Buy 6 treats.` all on one line. That's expected.

For now, a `ValueError` crash is the right result for nonsense input. In
assignment 13 you'll learn to catch it and ask again politely.

## Your tasks

Build `starter/owl.py`:

1. Ask `How many hours did you sleep? ` (exactly, with a space after the
   `?`) and store the answer as a `float` in `hours`.
2. Ask `How many cups of coffee? ` and store it as an `int` in `cups`.
3. Print `Hoo! H hours of sleep and C cups of coffee.` with `H` shown to 1
   decimal place (`7.5`, `8.0`).
4. If `hours` is below 0 or above 24, print
   `The owl blinks. Nobody sleeps H hours!` (H to 1 decimal place). If
   `cups` is negative, print `The owl blinks. Negative coffee?`. In both
   cases, stop there.
5. Otherwise, work out `energy = hours * 10 + cups * 5`, print
   `Energy score: E` (`E` rounded to a whole number, using `:.0f`), then the
   verdict:
   - 90 or more: `Verdict: legendary owl energy.`
   - 70 or more: `Verdict: a fine, wise day ahead.`
   - 50 or more: `Verdict: a sleepy owl. Nap at lunch?`
   - below 50: `Verdict: go back to the nest.`
6. Finally, if `cups` is more than 4, also print
   `The owl hoots: too much coffee! Try water.`

## Done when

All 12 cases in `examples/EXAMPLES.md` pass. Three of them:

| You type | Output (after the questions) |
|----------|------------------------------|
| `7.5` then `2` | `Hoo! 7.5 hours of sleep and 2 cups of coffee.` / `Energy score: 85` / `Verdict: a fine, wise day ahead.` |
| `25` then `0` | `Hoo! 25.0 hours of sleep and 0 cups of coffee.` / `The owl blinks. Nobody sleeps 25.0 hours!` |
| `lots` | crashes with `ValueError` after the first question |

```bash
python3 -m unittest discover -s tests -v
```

You can also run it yourself and type answers: `python3 starter/owl.py`.

## Stretch goal

Ask a third question, `Did you exercise? (y/n) `, and add 10 to the energy
when the answer is `y`. (Compare strings with `==`.)

## Reflect

- `input` always gives a string. What would `"7" * 10` produce, and why is
  that a sneaky bug?
- Is it the owl's fault when it crashes on `lots`? What should a friendlier
  owl do?

## Hints

<details><summary>Hint 1</summary>

Convert straight away: `hours = float(input("How many hours did you sleep? "))`.

</details>

<details><summary>Hint 2</summary>

"Below 0 or above 24" is `hours < 0 or hours > 24`. Use `if ... elif ...
else:`, and put the energy and verdict code inside the `else`.

</details>

<details><summary>Hint 3</summary>

The coffee warning is a separate `if` (not `elif`), indented inside the same
`else` as the verdict, so it runs in addition to it.

</details>
