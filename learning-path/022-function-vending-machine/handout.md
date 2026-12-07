# 022 · The Function Vending Machine

**Unit 3: The brain: logic and tests** · Assignment 22 of 100 · Type: **Extend** · Time: about 40 minutes

## Mission

Put in a list of numbers, press a button, and out comes one number: the
sum, the average, the biggest… The Function Vending Machine keeps its
buttons in a dictionary of **functions**. Stock it with two new buttons,
`latest` and `count`, and a slot that lets anyone add their own.

## What you'll learn

- **Functions are values**: you can store them in variables, lists and
  dictionaries, and pass them to other functions.
- **Dispatch**: choosing which function to run by looking it up by name.
- Handling missing values (`None`) before doing maths.

## Why it matters

This is how Kiro turns a day's entries into one number. Each metric has an
"aggregate" setting: `sum` for water, `average` for mood, `max` for a
personal best, `latest` for body weight, `count` for "times I did it".
`aggregate()` in `backend/store.py` and `combine()` in `web/js/util.js` look
the setting up and call the matching function, exactly like this machine.

## The concept

A function's name without brackets **is** the function, a value like any
other:

```python
def shout(text):
    return text.upper() + "!"

def whisper(text):
    return text.lower() + "..."

say = shout            # no brackets: we store the function, we don't call it
say("hi")              # 'HI!'
```

Put functions in a dictionary, and you can pick one by name at run time.
This is called **dispatch**:

```python
VOICES = {"shout": shout, "whisper": whisper}

def speak(text, voice):
    if voice not in VOICES:
        raise ValueError(f"unknown voice: {voice!r}")
    return VOICES[voice](text)        # look up, then call

speak("Hello", "whisper")             # 'hello...'
```

Adding a new behavior is now one line in the dictionary, not another
`elif`. Built-in functions are values too: `{"biggest": max}` works.

Kiro's entries can have no value (`None`), so the machine removes those
before most calculations. `count` is the exception: it counts entries, not
values.

## Your tasks

`starter/vending.py` can already `sum`, `average`, `max` and `min`.

1. Add a `latest` button: the last value in the list (values arrive in time
   order).
2. Add a `count` button: how many entries there are, **including** `None`
   ones, and `0` for an empty list. (So `count` must be handled before the
   `None` values are removed.)
3. Write `register(name, function)`, which adds a new button (so
   `combine(values, name)` uses it), and `buttons()`, which returns the
   button names in alphabetical order.

## Done when

All 13 cases in `examples/EXAMPLES.md` pass. Three of them:

| Call | Result |
|------|--------|
| `combine([5, 3, 8, 2], "latest")` | `2` |
| `combine([1, None, 2], "count")` | `3` |
| `combine([1, 2], "median")` | raises `ValueError` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Register a `range` button with a **lambda**: the biggest value minus the
smallest.

## Reflect

- How many places in the code would you change to add a `median` button?
  How many would it have been with an `if`/`elif` chain?
- Why does `count` treat `None` differently from the others?

## Hints

<details><summary>Hint 1</summary>

`latest` is `lambda values: values[-1]`, or a small `def`. Add it to
`BUTTONS`.

</details>

<details><summary>Hint 2</summary>

In `combine`, after the unknown-name check: `if how == "count": return
len(values)`. Then remove the `None`s.

</details>

<details><summary>Hint 3</summary>

`register` is `BUTTONS[name] = function`. `buttons()` is
`sorted(BUTTONS)` (a dictionary's keys sort just like a list).

</details>
