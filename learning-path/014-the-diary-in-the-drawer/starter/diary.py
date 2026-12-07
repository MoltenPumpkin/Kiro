"""
diary.py: a secret diary that remembers.

Commands: write TEXT, read, search WORD, count, wipe, quit
Entries are kept in diary.txt, one per line, in the current folder.
"""

from pathlib import Path

DIARY = Path("diary.txt")


def load_entries(path):
    """Return the entries in the file at `path`, as a list of strings.

    One entry per line; blank lines are skipped. If the file doesn't exist
    yet, return an empty list.
    """
    return []  # TODO


def add_entry(path, text):
    """Add `text` as a new line at the end of the file (create it if needed)."""
    # TODO


def find(entries, word):
    """Return the entries that contain `word`, ignoring capital letters."""
    return []  # TODO


def wipe(path):
    """Empty the diary file."""
    # TODO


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
            # TODO: "Write what?" if rest is empty; otherwise save it, print "Saved."
            pass
        elif command == "read":
            # TODO: number every entry ("1. text"), or "The diary is empty."
            pass
        elif command == "search":
            # TODO: "Found N:" then "  - entry" lines, or "No entries mention 'WORD'."
            pass
        elif command == "count":
            # TODO: "N entries"
            pass
        elif command == "wipe":
            # TODO: ask "Type YES to wipe the diary: "; "Wiped." or "Kept."
            pass
        elif command != "":
            print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()
