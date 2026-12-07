# Bugs in 032 Little Bobby Tables Returns

There were **2** bugs: two queries built by pasting values into SQL text.

## Bug 1: `sign` pastes the name and message into the INSERT

- **Where:** `guestbook.py`, `sign`:
  `f"INSERT INTO entries (name, message) VALUES ('{name}', '{message}')"`.
- **What happened:** an apostrophe (`O'Neal`) ended the SQL string early, a
  syntax error. A crafted name like `Robert'); DROP TABLE entries;--` turned
  into a second SQL statement. (Python's `execute` refuses to run two
  statements at once, so it raised an error instead of dropping the table,
  but other tools wouldn't be so kind.)
- **Fix:** `con.execute("INSERT INTO entries (name, message) VALUES (?, ?)",
  (name, message))`.
- **Cases that show it:** "An apostrophe", "Bobby Tables signs the book",
  "A message with quotes".

## Bug 2: `search` pastes the word into the LIKE pattern

- **Where:** `guestbook.py`, `search`: `f"... WHERE message LIKE '%{word}%' ..."`.
- **What happened:** the search text became SQL. `x' OR 'a'='a` made the
  condition true for every row and showed every message.
- **Fix:** `"... WHERE message LIKE ? ORDER BY id", (f"%{word}%",)`.
- **Cases that show it:** "Injection in the search", "Searching for an
  apostrophe".
