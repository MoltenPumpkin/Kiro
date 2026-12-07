# 010 · BOSS: Habit Hamster HQ

**Unit 1: First steps in Python** · Assignment 10 of 100 · Type: **Build** (boss level) · Time: about 45 minutes

## Mission

Hammy is back, and now runs headquarters! Build Hammy's daily check-in: it
asks how much of each habit you did today, then prints a report with
progress bars, a verdict per habit, and an overall score. This is a tiny
version of Kiro's quick-log, built from everything in unit 1.

```text
Hammy's report
water      [#######---]   6/8   KEEP GOING
push-ups   [##########]  20/20  GOAL
pages      [----------]   0/10  MISSED
Goals met: 1 of 3
Overall: 68%
Nice work. Squeak!
```

## What you'll learn

Nothing brand new: this boss level combines **strings and f-strings** (3),
**decisions** (4), **input** (5), **loops** (7), **dictionaries** (8) and
**functions** (9) into one program. The new skill is **putting pieces
together**: splitting a bigger job into small functions.

## Why it matters

This is Kiro's core loop in miniature. Kiro's Today page goes through your
metrics, shows each one's progress towards its goal, and lets you log a
value. `python3 app.py log water 2` does the same from the terminal.
Splitting the job into small functions is how `backend/store.py` is
organized too.

## The concept

**Decomposition** means splitting a big task into small functions that each
do one thing, then a short `main()` function that calls them in order.
Here's the shape, for a different program:

```python
def ask_score(player):
    text = input(f"Score for {player}? ").strip()
    if text.isdigit():           # True only for digits like "42"
        return int(text)
    print("  Not a whole number. Counting 0.")
    return 0

def main():
    scores = {}
    for player in ["Ana", "Bo"]:
        scores[player] = ask_score(player)
    print(scores)

if __name__ == "__main__":
    main()
```

The last two lines mean "run `main()` only when this file is run directly".
They let the checks **import** your functions to test them one by one without
starting the whole program. Assignment 12 explains them properly; for now,
keep them as they are.

`"42".isdigit()` is `True`; `"-3".isdigit()`, `"2.5".isdigit()` and
`"lots".isdigit()` are all `False`. That's a way to check text before
`int()`, so the program never crashes.

`min(a, b)` gives the smaller of two values, the partner of `max`.

## Your tasks

Fill in the functions in `starter/hamster_hq.py` (each docstring says
exactly what to do), then `main()`:

1. `ask_count(habit)`: ask `How many HABIT today? `; return the whole number,
   or print `  Hammy only understands whole numbers. Counting 0.` and return
   0.
2. `progress_bar(done, goal, width=10)`: like `[#######---]`. The number of
   `#` is `done * width // goal`, but never more than `width`.
3. `verdict(done, goal)`: `MISSED` (0 done), `HAT TRICK` (at least double),
   `GOAL`, `SAVE` (at least 80%) or `KEEP GOING`.
4. `report_line(habit, done, goal)`: one line of the report (see the
   docstring for the exact layout).
5. `main()`: ask for every habit in `HABITS`, print an empty line, then
   `Hammy's report`, a report line per habit, `Goals met: N of M`,
   `Overall: P%`, and a closing message.

## Done when

All 12 cases in `examples/EXAMPLES.md` pass. Three of them:

| Case | Result |
|------|--------|
| `progress_bar(18, 20)` | `'[#########-]'` |
| `verdict(16, 20)` | `'SAVE'` |
| habits water 8, push-ups 20, pages 10; you type `6`, `20`, `0` | the report shown at the top of this handout |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a **streak line**: ask `How many days in a row have you met all goals? `
and print that many `*` after the report.

## Reflect

- Which function was easiest to test on its own? Which was hardest, and why?
- Overall uses `min(done, goal)` for each habit. Why shouldn't 40 push-ups
  make up for missing all your water?

## Hints

<details><summary>Hint 1</summary>

`progress_bar`: `filled = min(width, done * width // goal)`, then
`"[" + "#" * filled + "-" * (width - filled) + "]"`.

</details>

<details><summary>Hint 2</summary>

In `main()`, store the answers in a dictionary `done = {}` in the first
loop, then loop over `HABITS` again for the report.

</details>

<details><summary>Hint 3</summary>

Overall is the sum of `min(done[h], HABITS[h])` over all habits, divided by
the sum of the goals; print it with `:.0%`. The closing message is
`Squeak! Perfect day!` when every goal is met, `Tomorrow is a new day.` when
none are, and `Nice work. Squeak!` otherwise.

</details>
