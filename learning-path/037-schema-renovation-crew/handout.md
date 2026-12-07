# 037 · Schema Renovation Crew

**Unit 4: Storing data with SQLite** · Assignment 37 of 100 · Type: **Build** · Time: about 55 minutes

## Mission

The Notes app is getting new features: pinned notes, a "created" date,
and tags. But people already have notes saved in the old layout, and they
will be very upset if a single note disappears. Build the renovation crew:
code that upgrades any old database to the new layout, safely, as many
times as it's run.

## What you'll learn

- A **schema**: the layout of a database (its tables and columns).
- **Migrations**: code that changes an existing schema without losing data.
- `ALTER TABLE ... ADD COLUMN` and `PRAGMA table_info`.
- Making an operation **idempotent** (safe to run again).

## Why it matters

This is exactly how Kiro upgrades your `my_data.db`. Open `backend/db.py`:
`TABLES` holds every table in its newest layout, `NEW_COLUMNS` lists the
columns added after the first release, `column_names()` uses `PRAGMA
table_info`, and `set_up()` adds whatever an older file is missing. It runs
every time Kiro starts.

## The concept

A database's **schema** is its layout. When a program grows, its schema
changes, but the files people already have don't change by themselves. A
**migration** brings an old file up to date.

Two tools do most of the work:

```sql
PRAGMA table_info(pets);                          -- one row per column
ALTER TABLE pets ADD COLUMN sound TEXT NOT NULL DEFAULT '';
```

`PRAGMA table_info` returns rows like `(0, 'id', 'INTEGER', 0, None, 1)`:
the column's position, **name** (index 1), type, and so on. A table that
doesn't exist gives no rows.

`ADD COLUMN` adds a column to every existing row. A `NOT NULL` column needs
a `DEFAULT`, because the old rows need *some* value.

`sqlite_master` is SQLite's own table listing the tables:
`SELECT name FROM sqlite_master WHERE type = 'table'`.

A migration must be **idempotent**: running it a second time changes
nothing. So check before you change:

```python
existing = [row[1] for row in con.execute("PRAGMA table_info(pets)")]
if "sound" not in existing:
    con.execute("ALTER TABLE pets ADD COLUMN sound TEXT NOT NULL DEFAULT ''")
```

(Table and column names can't be `?` placeholders. That's fine here,
because they come from your own constants, never from a user.)

## Your tasks

`starter/migrate.py` has the old layout, `NEW_TABLES` (the newest layout)
and `NEW_COLUMNS` (what was added). Write:

1. `columns(con, table)`: the column names of a table, in order (`[]` if
   the table doesn't exist).
2. `create_new_layout(con)`: run every `NEW_TABLES` statement (a brand new
   install). Commit.
3. `upgrade(con)`: create each missing table (`"create table tags"`), then
   add each missing column (`"add column notes.pinned"`). Commit, and return
   the list of changes made, `[]` if there was nothing to do.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Each starts from an **old**
database with 2 notes. Three of them:

| Steps | Results |
|-------|---------|
| upgrade | `['create table tags', 'add column notes.pinned', 'add column notes.created']` |
| upgrade, upgrade | the second gives `[]` |
| upgrade, all_notes | `[[1, 'Buy milk', 0, ''], [2, 'Call Gran', 0, '']]` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a `schema_version` table holding one number, and only run the
migrations newer than that number. (Bigger apps work this way.)

## Reflect

- Why does `create_new_layout` followed by `upgrade` still need to add
  columns when run on an old file?
- What could go wrong if a migration *renamed* a column instead?

## Hints

<details><summary>Hint 1</summary>

`columns`: `[row[1] for row in con.execute(f"PRAGMA table_info({table})")]`.

</details>

<details><summary>Hint 2</summary>

`upgrade`: start with `changes = []` and `existing = tables(con)`. Loop over
`NEW_TABLES.items()`; for a name not in `existing`, run its SQL and append
`f"create table {name}"`.

</details>

<details><summary>Hint 3</summary>

Then loop `for table, column, definition in NEW_COLUMNS:` and, if `column
not in columns(con, table)`, run `f"ALTER TABLE {table} ADD COLUMN {column}
{definition}"` and append `f"add column {table}.{column}"`.

</details>
