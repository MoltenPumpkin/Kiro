# 004 · Goalie of Good Habits

**Unit 1: First steps in Python** · Assignment 4 of 100 · Type: **Extend** · Time: about 25 minutes

## Mission

Your habits are taking shots at goal, and the Goalie calls each one. Right
now the Goalie only knows three calls: *missed*, *goal* and *keep playing*.
Teach it a near-miss **SAVE**, a **HAT TRICK** for doubling your goal, and a
**REF** whistle for numbers that make no sense.

## What you'll learn

- **Decisions** with `if`, `elif` and `else`.
- **Comparisons**: `==`, `!=`, `<`, `<=`, `>`, `>=`.
- **Booleans** (`True` / `False`) and combining checks with `and` / `or`.
- Why the **order** of the checks matters.

## Why it matters

Kiro makes decisions constantly. A yes/no metric with no entry counts as
"no". A day only counts towards a streak if it reaches your goal. In
`backend/store.py`, `log()` decides whether to add to today's value or
replace it with a chain of `if` checks very like this one.

## The concept

A **comparison** gives a **boolean**: `True` or `False`.

```python
7 > 3      # True
7 == 3     # False  (== asks "is it equal?"; = stores a value)
7 != 3     # True   (not equal)
```

`if` runs its indented block only when the comparison is `True`. `elif`
("else if") is tried only if everything above it was `False`. `else`
catches whatever is left. Only **one** branch runs.

```python
temperature = 31
if temperature >= 30:
    print("Ice cream weather")
elif temperature >= 15:
    print("T-shirt weather")
else:
    print("Coat weather")
```

**Indentation** (the 4 spaces at the start of a line) shows which lines
belong to the `if`. Get it wrong and Python shows an `IndentationError`.

Order matters: Python stops at the first branch that matches. If the
`>= 15` check came first, 31 degrees would print "T-shirt weather"! Put the
most specific checks first.

You can combine comparisons: `a > 0 and b > 0` (both must be true),
`a < 0 or b < 0` (at least one).

## Your tasks

`starter/goalie.py` works already. Run it, then extend it:

1. **SAVE**: if `done` is at least 80% of `goal` (but below the goal),
   print `[SAVE] So close! N to go.`, where N is how many are left.
2. **HAT TRICK**: if `done` is at least **double** the goal, print
   `[HAT TRICK] You doubled your goal!` instead of the normal goal message.
3. **REF**: check the numbers before anything else. If `goal` is 0 or less,
   print `[REF] Set a goal above zero first.` If `done` is negative, print
   `[REF] Done can't be negative.` In both cases, skip the `Done N of M` line
   and the call. (Still print the `Habit:` line first.)

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| habit, goal, done | Output after `Habit: ...` |
|-------------------|---------------------------|
| push-ups, 20, 18 | `Done 18 of 20` / `[SAVE] So close! 2 to go.` |
| push-ups, 20, 40 | `Done 40 of 20` / `[HAT TRICK] You doubled your goal!` |
| push-ups, 0, 5 | `[REF] Set a goal above zero first.` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a **PENALTY**: if the habit's name is `"doomscrolling"`, flip the logic
so that doing *less* is the win.

## Reflect

- Exactly 80% (16 of 20) counts as a save. Which comparison makes that
  true: `>` or `>=`?
- What goes wrong if the HAT TRICK check comes after the GOAL check?

## Hints

<details><summary>Hint 1</summary>

80% of the goal is `goal * 0.8`. A save is `done >= goal * 0.8`, checked
after the goal checks (so it only catches what's below the goal).

</details>

<details><summary>Hint 2</summary>

Double is `goal * 2`. Put the HAT TRICK `if` before the GOAL `elif`, and turn
the goal line into an `elif`.

</details>

<details><summary>Hint 3</summary>

For REF, wrap the existing code: `if goal <= 0: ... elif done < 0: ...
else:` and indent all the old lines (`Done N of M` and the calls) one level
deeper, inside the `else`.

</details>
