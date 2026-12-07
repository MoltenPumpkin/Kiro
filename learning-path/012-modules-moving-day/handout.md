# 012 · Modules Moving Day

**Unit 2: Programs that remember** · Assignment 12 of 100 · Type: **Refactor** · Time: about 35 minutes

## Mission

It's moving day! `planner.py` labels your boxes and plans the van trips, and
it works. But it's one long tangle of copy-pasted code. Move the reusable
pieces into their own **module**, `helpers.py`, and leave `planner.py` short
and readable, **without changing a single character of the output**.

## What you'll learn

- **Modules**: any `.py` file can be **imported** by another.
- `import helpers` versus `from helpers import box_label`.
- The `if __name__ == "__main__":` line, and why it matters.
- **Refactoring**: changing how code is organized without changing what it
  does.

## Why it matters

Kiro is split into modules: `backend/db.py` opens the database,
`backend/store.py` reads and writes data, `backend/api.py` answers web
requests, and `server.py` imports them and starts everything. Each file has
one job, so you can find things and change one part without breaking the
others.

## The concept

A **module** is a Python file. If `shapes.py` contains:

```python
def square_area(side):
    return side * side
```

then another file in the same folder can use it:

```python
import shapes
print(shapes.square_area(4))       # 16

from shapes import square_area      # or import just one name
print(square_area(5))               # 25
```

**Importing runs the whole file once.** Any `print` at the top level of
`shapes.py` would run on import, which is rarely what you want. So code that
should only run when the file is started directly goes in a guard:

```python
def main():
    print(square_area(3))

if __name__ == "__main__":
    main()
```

Python sets the special variable `__name__` to `"__main__"` for the file you
run, and to the module's name (`"shapes"`) when it's imported. So `main()`
runs for `python3 shapes.py`, but not for `import shapes`.

**Refactoring** means improving the structure of working code while keeping
its behavior identical. The checks pass *before* you start; your job is to
keep them passing after every small step.

## Your tasks

1. Run `starter/planner.py` and the checks. They already pass.
2. Create `starter/helpers.py` with four functions, moving the logic out of
   `planner.py`:
   - `box_label(number, name, weight)`: one label line,
   - `total_weight(boxes)`,
   - `heaviest(boxes)`: the `[name, weight]` of the heaviest box,
   - `plan_trips(boxes, capacity)`: a list of trips, each a list of box names.
3. Make `planner.py` import from `helpers`, keep the data at the top, put the
   printing in a `main()` function, and add the `__name__` guard.
4. Remove the copy-paste: each calculation should be written once.
5. Run the checks after every step. Tick `tests/CHECKLIST.md`.

## Done when

- The checks still pass (all 10 cases, outputs unchanged). For example:

| boxes, van_capacity | Output includes |
|---------------------|------------------|
| books 18, kitchen 12, clothes 7, lamp 3; 30 | `Trip 1: books, kitchen` / `Trip 2: clothes, lamp` |
| (no boxes); 30 | `No boxes to move.` |
| piano 250; 30 | `piano is too heavy for the van!` |

- `python3 -c "import helpers"` (run inside `starter/`) prints nothing.
- Everything in `tests/CHECKLIST.md` is ticked.

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a test file of your own, `tests/test_helpers.py`, that imports
`helpers` and checks `plan_trips` directly. (Assignment 21 covers writing
tests properly; copy the shape of the existing test file.)

## Reflect

- How did you know your refactor didn't break anything?
- What's a good rule for deciding what goes in `helpers.py` and what stays in
  `planner.py`?

## Hints

<details><summary>Hint 1</summary>

Work in small steps: move one function, run the checks, then the next.
Start with `box_label`: find the f-string that builds a label (it appears
twice) and make it a function.

</details>

<details><summary>Hint 2</summary>

`plan_trips` keeps a `current` trip and its weight. A box that fits goes in;
one that doesn't starts a new trip. Boxes heavier than the van are left out
(the planner prints the warning for them).

</details>

<details><summary>Hint 3</summary>

Keep the exact output text by copying the f-strings, not retyping them.
To join names with commas in one step, use `", ".join(names)`, which gives
`"a, b, c"` for `["a", "b", "c"]`. `planner.py` needs `from helpers import box_label, total_weight, heaviest,
plan_trips` at the top.

</details>
