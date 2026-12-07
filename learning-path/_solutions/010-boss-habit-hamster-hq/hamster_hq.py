"""
hamster_hq.py: Hammy's daily habit check-in.

Run it:  python3 hamster_hq.py
"""

# Each habit and its daily goal. Keep this on one line: the checks change it.
HABITS = {"water": 8, "push-ups": 20, "pages": 10}


def ask_count(habit):
    """Ask how much of `habit` was done today; 0 if the answer isn't a whole number."""
    text = input(f"How many {habit} today? ").strip()
    if text.isdigit():
        return int(text)
    print("  Hammy only understands whole numbers. Counting 0.")
    return 0


def progress_bar(done, goal, width=10):
    """Return a bar like "[#######---]"."""
    filled = min(width, done * width // goal)
    return "[" + "#" * filled + "-" * (width - filled) + "]"


def verdict(done, goal):
    """Return a word for how the habit went."""
    if done == 0:
        return "MISSED"
    if done >= goal * 2:
        return "HAT TRICK"
    if done >= goal:
        return "GOAL"
    if done >= goal * 0.8:
        return "SAVE"
    return "KEEP GOING"


def report_line(habit, done, goal):
    """Return one line of the report."""
    return f"{habit:<10} {progress_bar(done, goal)} {done:>3}/{goal:<3} {verdict(done, goal)}"


def main():
    """Ask about every habit, then print the report."""
    done = {}
    for habit in HABITS:
        done[habit] = ask_count(habit)

    print()
    print("Hammy's report")
    met = 0
    counted = 0
    total_goal = 0
    for habit in HABITS:
        goal = HABITS[habit]
        print(report_line(habit, done[habit], goal))
        if done[habit] >= goal:
            met += 1
        counted += min(done[habit], goal)
        total_goal += goal

    print(f"Goals met: {met} of {len(HABITS)}")
    print(f"Overall: {counted / total_goal:.0%}")
    if met == len(HABITS):
        print("Squeak! Perfect day!")
    elif met == 0:
        print("Tomorrow is a new day.")
    else:
        print("Nice work. Squeak!")


if __name__ == "__main__":
    main()
