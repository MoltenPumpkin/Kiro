"""
roster.py: clean up the Chess Club's member list.

    python3 roster.py members.csv cleaned.csv

Reads a CSV with the columns name, email, joined. Names are stripped and
put in Title Case, emails stripped and lowercased; rows without a name are
skipped. Members are sorted by name and written to the output file.
"""

import sys
from pathlib import Path

FIELDS = ["name", "email", "joined"]


def parse_csv(text):
    """Split CSV text into rows (lists of strings), handling quotes by hand."""
    rows = []
    row = []
    field = ""
    in_quotes = False
    i = 0
    while i < len(text):
        ch = text[i]
        if in_quotes:
            if ch == '"':
                if i + 1 < len(text) and text[i + 1] == '"':
                    field += '"'
                    i += 1
                else:
                    in_quotes = False
            else:
                field += ch
        else:
            if ch == '"':
                in_quotes = True
            elif ch == ",":
                row.append(field)
                field = ""
            elif ch == "\n" or ch == "\r":
                if ch == "\r" and i + 1 < len(text) and text[i + 1] == "\n":
                    i += 1
                row.append(field)
                if row != [""]:
                    rows.append(row)
                row = []
                field = ""
            else:
                field += ch
        i += 1
    if field != "" or row != []:
        row.append(field)
        if row != [""]:
            rows.append(row)
    return rows


def to_csv_line(fields):
    """Join fields into one CSV line, quoting the ones that need it."""
    parts = []
    for f in fields:
        needs = False
        for special in [",", '"', "\n", "\r"]:
            if special in f:
                needs = True
        if needs:
            parts.append('"' + f.replace('"', '""') + '"')
        else:
            parts.append(f)
    return ",".join(parts) + "\n"


def main(argv):
    if len(argv) != 2:
        sys.exit("Use: python3 roster.py members.csv cleaned.csv")
    source, target = Path(argv[0]), Path(argv[1])
    if not source.exists():
        sys.exit(f"Can't find {source.name}")

    rows = parse_csv(source.read_text(encoding="utf-8"))
    header = rows[0] if rows else []
    if "name" not in header:
        sys.exit(f"{source.name} needs a name column")

    members = []
    skipped = 0
    for values in rows[1:]:
        row = {}
        for i in range(len(header)):
            row[header[i]] = values[i] if i < len(values) else None
        name = (row.get("name") or "").strip().title()
        if not name:
            skipped += 1
            continue
        email = (row.get("email") or "").strip().lower()
        joined = (row.get("joined") or "").strip()
        members.append([name, email, joined])

    members.sort(key=lambda m: m[0].lower())
    text = to_csv_line(FIELDS)
    for m in members:
        text += to_csv_line(m)
    target.write_text(text, encoding="utf-8")
    print(f"Cleaned {len(members)} members (skipped {skipped}).")


if __name__ == "__main__":
    main(sys.argv[1:])
