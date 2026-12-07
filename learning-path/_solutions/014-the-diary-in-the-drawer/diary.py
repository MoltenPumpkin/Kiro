"""
diary.py: a secret diary that remembers.

Commands: write TEXT, read, search WORD, count, wipe, quit
Entries are kept in diary.txt, one per line, in the current folder.
"""

from pathlib import Path

DIARY = Path("diary.txt")


def load_entries(path):
    """Return the entries in the file at `path` (blank lines skipped)."""
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()
    return [line for line in lines if line.strip() != ""]


def add_entry(path, text):
    """Add `text` as a new line at the end of the file (create it if needed)."""
    with open(path, "a", encoding="utf-8") as file:
        file.write(text + "\n")


def find(entries, word):
    """Return the entries that contain `word`, ignoring capital letters."""
    return [entry for entry in entries if word.lower() in entry.lower()]


def wipe(path):
    """Empty the diary file."""
    path.write_text("", encoding="utf-8")


def main():
    print("Your diary. Commands: write TEXT, read, search WORD, count, wipe, quit")
    while True:
        line = input("> ").strip()
        words = line.split(" ", 1)
        command = words[0].lower()
        rest = words[1].strip() if len(words) > 1 else ""

        if command == "quit":
            print("Diary closed.")
            break
        elif command == "write":
            if rest == "":
                print("Write what?")
            else:
                add_entry(DIARY, rest)
                print("Saved.")
        elif command == "read":
            entries = load_entries(DIARY)
            if len(entries) == 0:
                print("The diary is empty.")
            for i in range(len(entries)):
                print(f"{i + 1}. {entries[i]}")
        elif command == "search":
            matches = find(load_entries(DIARY), rest)
            if len(matches) == 0:
                print(f"No entries mention '{rest}'.")
            else:
                print(f"Found {len(matches)}:")
                for entry in matches:
                    print(f"  - {entry}")
        elif command == "count":
            print(f"{len(load_entries(DIARY))} entries")
        elif command == "wipe":
            answer = input("Type YES to wipe the diary: ")
            if answer.strip() == "YES":
                wipe(DIARY)
                print("Wiped.")
            else:
                print("Kept.")
        elif command != "":
            print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()
