# 014 · The Diary in the Drawer

**Unit 2: Programs that remember** · Assignment 14 of 100 · Type: **Build** · Time: about 35 minutes

## Mission

Every program so far forgot everything the moment it ended. Not this one!
Build a secret diary that **saves** each entry to a file in its drawer
(`diary.txt`) and reads them back, even days later.

## What you'll learn

- **Files**: reading and writing text that lasts after the program ends.
- **Paths** with `pathlib.Path`.
- Opening files safely with `with open(...) as file:`.
- File **modes**: read, write (replace) and append.

## Why it matters

Kiro remembers everything you log because it writes it to a file on disk:
`my_data.db`. `backend/db.py` uses `pathlib.Path` to find that file and
create its folder if needed, exactly the tools you'll use here. (In unit 4
you'll swap the text file for a database.)

## The concept

A **file** keeps text on disk after your program ends. A **path** says where
a file is. `pathlib.Path` makes paths easy:

```python
from pathlib import Path

notes = Path("notes.txt")       # a file in the current folder
notes.exists()                  # True or False
notes.write_text("hello\n", encoding="utf-8")    # create or REPLACE the file
notes.read_text(encoding="utf-8")                 # "hello\n"
```

To **add** to the end of a file without replacing it, open it in **append
mode** (`"a"`):

```python
with open(notes, "a", encoding="utf-8") as file:
    file.write("another line\n")
```

The `with` block closes the file when it ends, even if an error happens
inside. Always use `with` (or `read_text` / `write_text`) so files are never
left half-written.

| Mode | Meaning |
|------|---------|
| `"r"` | read (the default) |
| `"w"` | write: creates the file, or **empties** it first |
| `"a"` | append: creates the file, or adds to the end |

`encoding="utf-8"` tells Python how to store letters like `é` or `ü`. Always
pass it, so your files read the same on every computer.

`"one\ntwo\n".splitlines()` gives `["one", "two"]`: a file's lines.

## Your tasks

The command loop in `starter/diary.py` is done. Fill in the four functions
(each docstring says exactly what to do), then the TODOs in the loop:

1. `load_entries(path)`: the diary's entries (non-blank lines), or `[]` if
   the file doesn't exist yet.
2. `add_entry(path, text)`: append one entry as a new line.
3. `find(entries, word)`: the entries containing `word`, ignoring capitals.
4. `wipe(path)`: empty the diary.
5. The commands: `write TEXT` → `Saved.` (or `Write what?`); `read` → each
   entry numbered (`1. text`) or `The diary is empty.`; `search WORD` →
   `Found N:` then `  - entry` lines, or `No entries mention 'WORD'.`;
   `count` → `N entries`; `wipe` → asks `Type YES to wipe the diary: `,
   then `Wiped.` or `Kept.`.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Each one checks what's printed
**and** what's in `diary.txt` afterwards. Three of them:

| diary.txt before | You type | Result |
|------------------|----------|--------|
| (no file) | `write Found a fossil`, `quit` | prints `Saved.`; diary.txt is `Found a fossil` |
| two entries | `read`, `quit` | `1. ...` and `2. ...` |
| two entries | `wipe`, `no`, `quit` | prints `Kept.`; the file is unchanged |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a `delete N` command that removes entry number N. (Read all entries,
remove one from the list, then write the rest back with `write_text`.)

## Reflect

- What would happen to your diary if `add_entry` used mode `"w"` instead of
  `"a"`?
- Your program forgets nothing now. What else could break with files that
  couldn't break before?

## Hints

<details><summary>Hint 1</summary>

`load_entries`: if `not path.exists()`, return `[]`. Otherwise
`path.read_text(encoding="utf-8").splitlines()`, keeping only lines where
`line.strip() != ""`.

</details>

<details><summary>Hint 2</summary>

`find`: compare lowercased versions: `word.lower() in entry.lower()`.

</details>

<details><summary>Hint 3</summary>

`wipe` is one line: `path.write_text("", encoding="utf-8")`. In the loop,
the `read` command loops with `range(len(entries))` to number them.

</details>
