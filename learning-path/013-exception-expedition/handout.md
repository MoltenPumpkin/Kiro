# 013 · Exception Expedition

**Unit 2: Programs that remember** · Assignment 13 of 100 · Type: **Extend** · Time: about 35 minutes

## Mission

An explorer logs their steps each evening. The logbook program works, until
someone types `twelve`, and the whole expedition crashes. Make it tough:
catch bad input, explain the problem kindly, and keep going.

## What you'll learn

- **Exceptions**: Python's way of reporting that something went wrong.
- Catching them with `try` / `except`.
- Raising your own with `raise ValueError("...")`.
- Handling the end of input (`EOFError`).

## Why it matters

Kiro must never crash because of one bad value. When you send it something
odd, its API answers with a clear message instead of falling over:
`backend/api.py` catches errors and turns them into replies like "value must
be a number". The pattern there is the one you'll practice: functions
**raise** a clear error, and the caller **catches** it and tells the user.

## The concept

When something goes wrong, Python **raises an exception**: an error object
with a type and a message. If nothing catches it, the program crashes and
prints it.

```python
int("twelve")    # ValueError: invalid literal for int() with base 10: 'twelve'
```

`try` / `except` catches it:

```python
try:
    age = int(text)
except ValueError:
    print("That's not a whole number.")
```

Python runs the `try` block; if a `ValueError` happens inside, it jumps to
the `except` block instead of crashing. `except ValueError as error:` also
gives you the exception, and `str(error)` (or `{error}` in an f-string) is
its message.

You can **raise** your own, with a message that explains the problem:

```python
def parse_age(text):
    age = int(text)
    if age < 0:
        raise ValueError("an age can't be negative")
    return age
```

Raising inside an `except` block replaces one error with a friendlier one.

`input()` raises **`EOFError`** ("end of file") when there's nothing more to
read, for example when you press Ctrl+D, or when the input was a file that
ran out.

## Your tasks

`starter/expedition.py` works for good input. Extend it:

1. `parse_steps(text)` should accept commas in numbers (`12,000`) and
   spaces around them.
2. If the text isn't a whole number, raise
   `ValueError("'TEXT' is not a whole number")`, with the stripped text in
   quotes. If it's negative, raise `ValueError("steps can't be negative")`.
3. In the main loop, catch the `ValueError` and print
   `  Oops: MESSAGE. Try again.` instead of crashing.
4. If the input runs out before `done`, finish normally as if `done` had
   been typed.

## Done when

All 13 cases in `examples/EXAMPLES.md` pass. Three of them:

| Call or input | Result |
|---------------|--------|
| `parse_steps("12,000")` | `12000` |
| `parse_steps("twelve")` | raises `ValueError` |
| you type `twelve` in the program | `  Oops: 'twelve' is not a whole number. Try again.` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a `finally:` block to the main loop's `try` that counts how many
answers were typed in total, good or bad, and print that count at the end.

## Reflect

- Why is it better for `parse_steps` to *raise* an error than to print one?
  Who decides what to do about it?
- What could go wrong with a bare `except:` that catches *every* error?

## Hints

<details><summary>Hint 1</summary>

`text.strip().replace(",", "")` removes spaces around the number and every
comma inside it.

</details>

<details><summary>Hint 2</summary>

Wrap the `int(...)` call: `try: steps = int(cleaned)` then
`except ValueError: raise ValueError(f"{text.strip()!r} is not a whole
number")`. (`!r` shows a string with quotes around it.)

</details>

<details><summary>Hint 3</summary>

Put `text = input(...)` inside `try:` with `except EOFError: break`. For the
steps, `try: steps = parse_steps(text)`,
`except ValueError as error: print(f"  Oops: {error}. Try again.")` then
`continue`.

</details>
