"""
expedition.py: an explorer's step log.

Type the steps walked each day; type "done" to finish.
"""


def parse_steps(text):
    """Return the number of steps in `text` as an int.

    TODO: accept "12,000" and " 7 ". Raise ValueError with a clear message
    for text that isn't a whole number, and for negative numbers.
    """
    return int(text)


def main():
    total = 0
    days = 0
    while True:
        # TODO: if the input runs out (EOFError), finish as if "done" was typed
        text = input("Steps today (or done): ")
        if text.strip().lower() == "done":
            break
        # TODO: catch the ValueError and print "  Oops: MESSAGE. Try again."
        steps = parse_steps(text)
        total += steps
        days += 1
        print(f"  Logged {steps}. Total: {total}")

    if days == 0:
        print("No days logged.")
    else:
        print(f"Expedition over: {days} days, {total} steps, {total / days:.0f} a day on average.")


if __name__ == "__main__":
    main()
