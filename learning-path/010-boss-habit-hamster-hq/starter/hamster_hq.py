"""
hamster_hq.py: Hammy's daily habit check-in.

Run it:  python3 hamster_hq.py
"""

# Each habit and its daily goal. Keep this on one line: the checks change it.
HABITS = {"water": 8, "push-ups": 20, "pages": 10}


def ask_count(habit):
    """Ask "How many HABIT today? " and return the answer as a whole number.

    If the answer (with spaces stripped) isn't made of digits only, print
    "  Hammy only understands whole numbers. Counting 0." and return 0.
    """
    return 0  # TODO


def progress_bar(done, goal, width=10):
    """Return a bar like "[#######---]": `width` characters between brackets.

    The number of "#" is done * width // goal, but never more than `width`.
    The rest are "-".
    """
    return "[]"  # TODO


def verdict(done, goal):
    """Return one word (or two) for how the habit went:

    "MISSED"     nothing done
    "HAT TRICK"  at least double the goal
    "GOAL"       at least the goal
    "SAVE"       at least 80% of the goal
    "KEEP GOING" anything else
    """
    return ""  # TODO


def report_line(habit, done, goal):
    """Return one report line, for example
    "water      [#######---]   6/8   KEEP GOING"

    The habit padded to 10 characters, a space, the progress bar, a space,
    `done` right-aligned in 3 characters, "/", `goal` left-aligned in 3
    characters, a space, then the verdict.
    """
    return ""  # TODO


def main():
    """Ask about every habit, then print the report."""
    # TODO 1: ask_count for each habit in HABITS; keep the answers in a dict
    # TODO 2: print an empty line, then "Hammy's report"
    # TODO 3: a report_line per habit
    # TODO 4: "Goals met: N of M" (a goal is met when done >= goal)
    # TODO 5: "Overall: P%": the sum of min(done, goal) over the sum of goals
    # TODO 6: "Squeak! Perfect day!" / "Tomorrow is a new day." / "Nice work. Squeak!"


# Run main() only when this file is run directly (assignment 12 explains).
if __name__ == "__main__":
    main()
