# 032 · Little Bobby Tables Returns

**Unit 4: Storing data with SQLite** · Assignment 32 of 100 · Type: **Debug** (2 bugs) · Time: about 45 minutes

## Mission

The café's guestbook lets visitors sign and leave a message. Then
`Shaquille O'Neal` stopped by and the guestbook crashed. Then someone
searched for `x' OR 'a'='a` and saw *every* private message. And then a
visitor named `Robert'); DROP TABLE entries;--` tried to sign... Find the
**2** unsafe queries and fix them, before the guestbook gets wiped.

## What you'll learn

- **SQL injection**: how pasting text into SQL lets users change the query.
- **Parameterized queries** with `?` placeholders: the fix.
- Using `LIKE` with a parameter (`'%' || ? || '%'`).

## Why it matters

Every SQL statement in Kiro uses `?` placeholders, never f-strings with
values in them: look at any `con.execute(...)` in `backend/store.py`.
Kiro takes text from your browser and from imported files, and that text
must never be able to change a query.

## The concept

Building SQL by pasting values into a string looks innocent:

```python
name = input("Name? ")
con.execute(f"SELECT * FROM users WHERE name = '{name}'")
```

But the value becomes **part of the SQL code**. If someone types
`x' OR '1'='1`, the database receives:

```sql
SELECT * FROM users WHERE name = 'x' OR '1'='1'
```

That's true for every row, so it returns everyone. This is **SQL
injection**, one of the most common security holes on the web. A harmless
apostrophe, as in `O'Neal`, breaks the query the same way (a syntax error).

The fix is to never put values in SQL text. Use **placeholders**, and pass
the values separately. The database treats them as plain data, whatever
they contain:

```python
con.execute("SELECT * FROM users WHERE name = ?", (name,))
```

For a partial match with `LIKE` (`%` means "any characters"), build the
pattern in SQL around the placeholder, or in Python before passing it:

```python
con.execute("SELECT * FROM notes WHERE text LIKE '%' || ? || '%'", (word,))
con.execute("SELECT * FROM notes WHERE text LIKE ?", (f"%{word}%",))   # same thing
```

(`||` joins strings in SQL.) Placeholders work for **values** only, not for
table or column names.

## Your tasks

1. Run the checks and read the failing cases.
2. Find the **2** functions in `starter/guestbook.py` that paste values into
   SQL, and rewrite their queries with `?` placeholders. The other functions
   are safe already: compare with them.
3. The search should still find the word anywhere in the message, ignoring
   capitals (SQLite's `LIKE` ignores case for English letters).

## Done when

All 10 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Results |
|-------|---------|
| sign as `Shaquille O'Neal`, list | the entry is there, apostrophe and all |
| sign twice, search `x' OR 'a'='a` | `[]`: no message contains that text |
| sign as `Robert'); DROP TABLE entries;--` | stored as a normal (odd) name; the table survives |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add `delete_by_name(con, name)`, safely, returning how many rows were
deleted (`cur.rowcount`).

## Reflect

- Why was the apostrophe crash actually *good news*?
- Placeholders can't be used for column names. How would you safely let a
  user choose which column to sort by? (Assignment 33 does exactly this.)

## Hints

<details><summary>Hint 1</summary>

Search for `f"` in the file. Any SQL f-string with a value in it is a bug.

</details>

<details><summary>Hint 2</summary>

`sign` becomes `INSERT INTO entries (name, message) VALUES (?, ?)` with
`(name, message)`.

</details>

<details><summary>Hint 3</summary>

`search` becomes `... WHERE message LIKE ? ORDER BY id` with `(f"%{word}%",)`.

</details>
