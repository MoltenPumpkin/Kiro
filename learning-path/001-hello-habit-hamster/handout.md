# 001 · Hello, Habit Hamster

**Unit 1: First steps in Python** · Assignment 1 of 100 · Type: **Build** · Time: about 20 minutes

## Mission

Meet **Hammy**, a sleepy hamster who wants to help you track your habits.
Right now Hammy only snores. Your mission is to wake Hammy up by changing
what the program prints. You'll run your very first Python program and edit
it.

## What you'll learn

- What a **program** is, and how to **run** one from the terminal.
- What `print(...)` does.
- What a **string** is (text in quotes).
- How to run the **checks** that tell you when an assignment is done.

## Why it matters

Kiro is a collection of Python programs. When you type `python3 app.py log
water 2` in Kiro, Python runs `app.py` from top to bottom, exactly as it
will run your `hamster.py`. Every message Kiro shows you in the terminal,
like `Kiro is running at http://127.0.0.1:8000` in `server.py`, is a
`print(...)`.

## The concept

A **program** is a text file of instructions. **Python** is the program that
reads that file and carries the instructions out, one line at a time, from
top to bottom. Python files end in `.py`.

The **terminal** (also called the command line) is a window where you type
commands. To run a Python file, you type `python3` and the file name:

```bash
python3 greeting.py
```

(On Windows, type `py` instead of `python3`.)

`print(...)` is an instruction that shows text in the terminal. The text in
the brackets is a **string**: a piece of text wrapped in quotes. Python shows
the text without the quotes. Here is a two-line program, `greeting.py`:

```python
# A comment: Python ignores lines starting with #.
print("Good morning!")
print("Time for breakfast.")
```

Running it shows:

```text
Good morning!
Time for breakfast.
```

If you forget a quote or a bracket, Python stops and shows a **SyntaxError**
with the line number. That's normal! Read the line number, fix the typo, and
run it again.

## Your tasks

0. **Set up.** Install Python 3.11 or newer from
   [python.org](https://www.python.org/downloads/) if `python3 --version`
   doesn't already show it. Install a code editor; Visual Studio Code is a
   good free choice.
1. Open a terminal **in this assignment's folder** (`001-hello-habit-hamster`).
   In VS Code: File → Open Folder, then Terminal → New Terminal.
2. Run Hammy as it is:
   ```bash
   python3 starter/hamster.py
   ```
   You should see `zzz...` twice.
3. Open `starter/hamster.py` in your editor and follow the three `TODO`
   comments. Save the file, then run it again to see your changes.
4. Run the checks (see below) and fix anything they complain about.

## Done when

- `python3 starter/hamster.py` prints exactly these first three lines:
  ```text
  Squeak! I'm Hammy, your habit hamster.
  Today we start tracking habits together.
  Let's go!
  ```
- It prints a fourth line of your own (any text, not empty).
- These checks pass. Run them from the assignment folder:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
  Each check prints `ok` when it passes. A `FAIL` shows what was expected and
  what your program printed.
- You've ticked everything in `tests/CHECKLIST.md`.

## Stretch goal

Draw Hammy! Add a few `print` lines after the others that make a tiny
hamster picture out of characters, like `(\_/)`. (Tip: a backslash `\` is
special inside a string; write it as `\\` to print one.)

## Reflect

- What happened when you deleted a closing quote? What did the error message
  point to?
- Python runs lines from top to bottom. What would happen if you put
  `print("Let's go!")` first?

## Hints

<details><summary>Hint 1</summary>

Change only the text between the quotes. `print("zzz...")` becomes
`print("Squeak! I'm Hammy, your habit hamster.")`.

</details>

<details><summary>Hint 2</summary>

The checks compare text exactly: capital letters, spaces and full stops all
count. Copy the expected lines from this handout.

</details>

<details><summary>Hint 3</summary>

`I'm` has an apostrophe. That's fine inside double quotes:
`"Squeak! I'm Hammy, your habit hamster."`. It would end a string written
with single quotes, like `'I'm'`.

</details>
