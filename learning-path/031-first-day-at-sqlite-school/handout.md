# 031 · First Day at SQLite School

**Unit 4: Storing data with SQLite** · Assignment 31 of 100 · Type: **Build** · Time: about 45 minutes

## Mission

It's the first day at SQLite School, and the register is still on paper.
Build a digital one: a real **database** file where you enroll students,
list them, count them, and find everyone in a grade.

## What you'll learn

- What a **database**, a **table**, a **row** and a **column** are.
- **SQL**: `CREATE TABLE`, `INSERT`, `SELECT`, and a first `WHERE`.
- Python's `sqlite3` module: connecting, `execute`, `fetchall`, `commit`.

## Why it matters

Kiro keeps every metric and entry in one SQLite file, `my_data.db`. Open
`backend/db.py`: it creates tables with `CREATE TABLE`, and every function
in `backend/store.py` reads and writes with SQL through `sqlite3`, exactly
like you'll do here. SQLite needs no server: the whole database is one
file.

## The concept

A **database** stores data in **tables**. A table is like a spreadsheet
with fixed **columns** (each with a type) and any number of **rows**.

**SQL** (Structured Query Language) is the language for talking to a
database:

```sql
CREATE TABLE IF NOT EXISTS planets (
    id INTEGER PRIMARY KEY,      -- a unique number, filled in automatically
    name TEXT NOT NULL,          -- NOT NULL: a value is required
    moons INTEGER NOT NULL
);
INSERT INTO planets (name, moons) VALUES ('Mars', 2);
SELECT name, moons FROM planets WHERE moons > 1;
SELECT COUNT(*) FROM planets;
```

From Python:

```python
import sqlite3

con = sqlite3.connect("space.db")                # opens (or creates) the file
con.execute("CREATE TABLE IF NOT EXISTS planets (id INTEGER PRIMARY KEY, name TEXT NOT NULL, moons INTEGER NOT NULL)")
cur = con.execute("INSERT INTO planets (name, moons) VALUES (?, ?)", ("Mars", 2))
cur.lastrowid                                    # the new row's id
con.commit()                                     # save the change for good
rows = con.execute("SELECT id, name, moons FROM planets ORDER BY id").fetchall()
# [(1, 'Mars', 2)]: a list of tuples, one per row
```

The `?` marks are **placeholders**: SQLite fills them in safely from the
tuple that follows. (Assignment 32 shows why you must never paste values
into SQL text yourself.) A one-value tuple needs a comma: `(7,)`.

`fetchall()` gives every row; `fetchone()` gives the first row (or
`None`). `ORDER BY id` keeps rows in the order they were added.

Changes like `INSERT` are kept in a **transaction** until you `commit()`.
If the program stops first, they're lost.

## Your tasks

Fill in the functions in `starter/school.py`. Each takes an open
connection `con` first:

1. `create_tables(con)`: a `students` table with `id` (integer primary
   key), `name` (text, required) and `grade` (integer, required).
2. `enroll(con, name, grade)`: add a student (name stripped) and return the
   new id. An empty name raises `ValueError`. Commit.
3. `list_students(con)`: every student as `[id, name, grade]`, in id order.
4. `count_students(con)`: how many students there are.
5. `in_grade(con, grade)`: the names of the students in that grade, in id
   order.

`python3 school.py` then runs a short demo with a real `school.db` file.
Run it twice: the students from the first run are still there!

## Done when

All 10 cases in `examples/EXAMPLES.md` pass. Each case is a list of steps
run on a fresh, empty database. Three of them:

| Steps | Results |
|-------|---------|
| enroll Ada (7), enroll Alan (8), list | `1`, `2`, `[[1, 'Ada', 7], [2, 'Alan', 8]]` |
| count, with nobody enrolled | `0` |
| enroll a blank name | `{'error': 'ValueError'}` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add `rename(con, student_id, new_name)` with `UPDATE students SET name = ?
WHERE id = ?`, and return whether a row was changed (`cur.rowcount`).

## Reflect

- What's the difference between the database **file** and the
  **connection**?
- What happens to an `INSERT` if you forget `commit()` and the program ends?

## Hints

<details><summary>Hint 1</summary>

`create_tables` is one `con.execute("CREATE TABLE IF NOT EXISTS students
(...)")`. `IF NOT EXISTS` makes it safe to run every time.

</details>

<details><summary>Hint 2</summary>

`list_students` returns tuples from `fetchall()`. Turn them into lists:
`[list(row) for row in rows]`.

</details>

<details><summary>Hint 3</summary>

`count_students`: `con.execute("SELECT COUNT(*) FROM students").fetchone()[0]`.
`in_grade` needs `WHERE grade = ?` with `(grade,)`.

</details>
