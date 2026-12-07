"""
roster.py: clean up the Chess Club's member list.

    python3 roster.py members.csv cleaned.csv

Reads a CSV with the columns name, email, joined. Names are stripped and
put in Title Case, emails stripped and lowercased; rows without a name are
skipped. Members are sorted by name and written to the output file.
"""

import csv
import sys
from pathlib import Path

FIELDS = ["name", "email", "joined"]


def main(argv):
    if len(argv) != 2:
        sys.exit("Use: python3 roster.py members.csv cleaned.csv")
    source, target = Path(argv[0]), Path(argv[1])
    if not source.exists():
        sys.exit(f"Can't find {source.name}")

    members = []
    skipped = 0
    with open(source, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if "name" not in (reader.fieldnames or []):
            sys.exit(f"{source.name} needs a name column")
        for row in reader:
            name = (row.get("name") or "").strip().title()
            if not name:
                skipped += 1
                continue
            email = (row.get("email") or "").strip().lower()
            joined = (row.get("joined") or "").strip()
            members.append([name, email, joined])

    members.sort(key=lambda m: m[0].lower())
    with open(target, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(FIELDS)
        writer.writerows(members)
    print(f"Cleaned {len(members)} members (skipped {skipped}).")


if __name__ == "__main__":
    main(sys.argv[1:])
