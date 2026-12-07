# 024 · Class Act Metrics

**Unit 3: The brain: logic and tests** · Assignment 24 of 100 · Type: **Build** · Time: about 45 minutes

## Mission

So far a metric has been loose variables: a name here, a unit there.
Give metrics some class! Build a `Metric` class that knows its own name,
kind, unit and goal, formats its own values, and judges whether a value
meets its goal.

## What you'll learn

- **Classes** and **objects**: a blueprint and the things built from it.
- `__init__` and `self`; **attributes** and **methods**.
- `__str__`: how an object describes itself.
- Checking arguments when an object is created.

## Why it matters

Every metric in Kiro has a name, a kind (count, number or yes/no), a unit
and a goal, and the same few questions keep coming up: how do I show this
value? Did it meet the goal? How far along is it? Kiro answers them with
helpers like `formatValue` and `isDone` (`web/js/util.js`). A class puts the
data and the answers in one place.

## The concept

A **class** is a blueprint; an **object** (or **instance**) is one thing
made from it. `__init__` runs when an object is created and stores its
**attributes** on `self` (the object being built). **Methods** are functions
inside the class; their first parameter is always `self`.

```python
class Pet:
    SOUNDS = {"dog": "Woof", "cat": "Meow"}       # shared by all pets

    def __init__(self, name, species="cat"):
        if species not in self.SOUNDS:
            raise ValueError(f"unknown species: {species!r}")
        self.name = name.strip().title()
        self.species = species

    def speak(self, times=1):
        return " ".join([self.SOUNDS[self.species]] * times)

    def __str__(self):
        return f"{self.name} the {self.species}"

rex = Pet("rex", "dog")      # calls __init__
rex.name                     # 'Rex'
rex.speak(2)                 # 'Woof Woof'
str(rex)                     # 'Rex the dog'
```

`__str__` is a **special method**: Python calls it whenever the object is
turned into text, for example by `print` or `str`.

## Your tasks

Build the `Metric` class in `starter/metric.py`. The docstrings give every
rule:

1. `__init__(name, kind="number", unit="", goal=None)`: clean the name
   (strip, lowercase) and check everything: no name, an unknown kind or a
   negative goal raise `ValueError`.
2. `format(value)`: `-` for no value, `Yes`/`No` for yes/no metrics, whole
   numbers for counts, `:g` for numbers, then the unit.
3. `met_goal(value)` and `progress(value)`.
4. `__str__`: like `water (number, L, goal 2)`.

The cases call your class through `tests/probe.py`, which creates a
`Metric` from a dictionary and calls one method.

## Done when

All 15 cases in `examples/EXAMPLES.md` pass. Three of them:

| Metric | Call | Result |
|--------|------|--------|
| water, number, unit `L`, goal 2 | `format(1.5)` | `'1.5 L'` |
| water, number, unit `L`, goal 2 | `progress(1.5)` | `0.75` |
| name `"  "` | (creating it) | raises `ValueError` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a `@property` called `is_yes_no` that returns `True` for boolean
metrics, and use it inside `format` and `met_goal`.

## Reflect

- What's the advantage of checking the arguments in `__init__`, rather than
  in every method?
- `KINDS` is shared by every metric. What would go wrong if each metric had
  its own copy that could be changed?

## Hints

<details><summary>Hint 1</summary>

Check in this order in `__init__`: the cleaned name is empty → `ValueError`;
`kind not in self.KINDS` → `ValueError`; `goal is not None and goal < 0` →
`ValueError`. Then store all four on `self`.

</details>

<details><summary>Hint 2</summary>

`format`: build the text first (`"-"`, `"Yes"`, `f"{int(value)}"` or
`f"{value:g}"`), then add `" " + self.unit` if there's a unit and a value.

</details>

<details><summary>Hint 3</summary>

`__str__`: start with a list `[self.kind]`, append the unit if there is one
and `f"goal {self.goal:g}"` if there's a goal, then
`f"{self.name} ({', '.join(parts)})"`.

</details>
