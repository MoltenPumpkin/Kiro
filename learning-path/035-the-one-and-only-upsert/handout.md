# 035 · The One and Only Upsert

**Unit 4: Storing data with SQLite** · Assignment 35 of 100 · Type: **Extend** · Time: about 50 minutes

## Mission

The Trophy Shelf has one spot per day for each kind of trophy, and the
database enforces it: try to add a second "gold" for the same day and it
refuses. That's right, but annoying. Add two smarter ways to record
trophies: **set** today's count (replacing it), and **add to** today's
count. Both in a single SQL statement.

## What you'll learn

- `UNIQUE` constraints, and the `IntegrityError` they raise.
- **Upserts**: `INSERT ... ON CONFLICT (...) DO UPDATE SET ...`.
- `excluded.column`: the value you tried to insert.

## Why it matters

Kiro stores every entry in its `metrics` table, which has `UNIQUE (tracker,
date, time)`: one all-day entry per metric per day. When you tap "+1" on the Today page, `log()` in
`backend/store.py` either adds to the existing value or replaces it. That's
the "add" and "set" modes you're about to build, using the same `ON
CONFLICT` upsert.

## The concept

A **constraint** is a rule the database enforces. `UNIQUE(a, b)` means no
two rows may have the same `a` *and* `b`:

```sql
CREATE TABLE votes (
    voter TEXT NOT NULL,
    poll TEXT NOT NULL,
    choice TEXT NOT NULL,
    UNIQUE (voter, poll)          -- one vote per voter per poll
);
```

Inserting a duplicate raises `sqlite3.IntegrityError`.

An **upsert** ("update or insert") says what to do on a clash instead:

```sql
INSERT INTO votes (voter, poll, choice) VALUES (?, ?, ?)
ON CONFLICT (voter, poll) DO UPDATE SET choice = excluded.choice;
```

If there's no row for that voter and poll, it inserts one. If there is,
it updates it. `excluded` is the row you *tried* to insert, so
`excluded.choice` is the new choice. To **add** rather than replace, refer to
the old value too: `SET score = score + excluded.score`.

Doing it in one statement matters: "SELECT, then decide whether to INSERT
or UPDATE" can go wrong if two requests arrive at once.

## Your tasks

`starter/trophies.py` can `award` trophies (refusing duplicates) and list
the shelf. Add:

1. `set_count(con, day, kind, count)`: put exactly `count` on the shelf for
   that day and kind, whether or not there was one.
2. `add_to(con, day, kind, n=1)`: add `n` to that day's count, starting from
   0 if there was none.
3. Both return the new count for that day and kind, and refuse counts below
   0 with `ValueError` (for `add_to`: a result below 0).

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Results |
|-------|---------|
| award gold, award gold again (same day) | `1`, `{'error': 'IntegrityError'}` |
| set gold to 3, set gold to 5 | `3`, `5` (one row, count 5) |
| add_to gold, add_to gold 2 | `1`, `3` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add `remove_one(con, day, kind)`: subtract 1, and delete the row when it
reaches 0.

## Reflect

- Why is the `UNIQUE` constraint in the database better than a check in
  Python?
- `add_to` with `n=-5` on a count of 3 must fail. Where did you put that
  check, and why there?

## Hints

<details><summary>Hint 1</summary>

`set_count`: `INSERT INTO shelf (day, kind, count) VALUES (?, ?, ?) ON
CONFLICT (day, kind) DO UPDATE SET count = excluded.count`.

</details>

<details><summary>Hint 2</summary>

`add_to`: the same, but `DO UPDATE SET count = count + excluded.count`.
Then read the new count back with `count_of`.

</details>

<details><summary>Hint 3</summary>

For `add_to`'s negative check, read the current count first
(`count_of(...)`, 0 if none) and raise before writing if `current + n < 0`.

</details>
