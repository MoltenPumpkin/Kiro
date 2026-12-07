"""
expedition.py: an explorer's step log.

Type the steps walked each day; type "done" to finish.
"""


def parse_steps(text):
    """Return the number of steps in `text` as an int.

    Accepts spaces around the number and commas inside it ("12,000").
    Raises ValueError for anything that isn't a whole number, or is negative.
    """
    cleaned = text.strip().replace(",", "")
    try:
        steps = int(cleaned)
    except ValueError:
        raise ValueError(f"{text.strip()!r} is not a whole number")
    if steps < 0:
        raise ValueError("steps can't be negative")
    return steps


def main():
    total = 0
    days = 0
    while True:
        try:
            text = input("Steps today (or done): ")
        except EOFError:
            break
        if text.strip().lower() == "done":
            break
        try:
            steps = parse_steps(text)
        except ValueError as error:
            print(f"  Oops: {error}. Try again.")
            continue
        total += steps
        days += 1
        print(f"  Logged {steps}. Total: {total}")

    if days == 0:
        print("No days logged.")
    else:
        print(f"Expedition over: {days} days, {total} steps, {total / days:.0f} a day on average.")


if __name__ == "__main__":
    main()
