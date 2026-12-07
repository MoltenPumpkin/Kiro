# 034 · Group Hug By

**Unit 4: Storing data with SQLite** · Assignment 34 of 100 · Type: **Build** · Time: about 50 minutes

## Mission

The Climbing Club logs every visit: who came, which day, and how many
minutes they climbed. The club captain wants answers: who visits most? Who
climbed the longest? What was the busiest day? Which months were biggest?
Answer each one with a single SQL query and let the database do the
counting.

## What you'll learn

- **Aggregate functions**: `COUNT`, `SUM`, `MIN`, `MAX`, `AVG`.
- `GROUP BY`: one result row per group.
- `HAVING`: filtering groups (where `WHERE` filters rows).
- `substr` to group dates by month.

## Why it matters

Kiro could add up entries in Python, but asking SQLite to do it is faster
and shorter. In unit 10 you'll speed up mini-Kiro's overview by replacing one
query per metric with a single `GROUP BY` query, the same tool you'll learn
here.

## The concept

An **aggregate function** turns many rows into one value:

```sql
SELECT COUNT(*), SUM(points), MAX(points) FROM games;
```

`GROUP BY` makes one result row **per group** instead of one overall:

```sql
SELECT player, COUNT(*), SUM(points)
FROM games
GROUP BY player                 -- one row per player
ORDER BY SUM(points) DESC;
```

`WHERE` filters rows **before** grouping; `HAVING` filters groups
**after**:

```sql
SELECT player, COUNT(*) AS games
FROM games
WHERE season = 2026            -- only this season's rows
GROUP BY player
HAVING COUNT(*) >= 3           -- only players with 3+ games
```

`AS` gives a result column a name you can reuse in `ORDER BY`.
`substr(date, 1, 7)` takes characters 1 to 7 of `"2026-12-07"`: the month
`"2026-12"`. Group by that to get monthly totals.

`ROUND(AVG(minutes), 1)` rounds inside SQL.

## Your tasks

Fill in the functions in `starter/club.py` with **one SQL query each**
(no Python loops that add things up). Every result row is a list:

1. `visits_per_member(con)`: `[member, visits]`, most visits first; ties
   A–Z.
2. `minutes_per_member(con)`: `[member, total minutes]`, most first; ties
   A–Z.
3. `first_and_last(con, member)`: `[first date, last date]`, or
   `[None, None]` for someone who never came.
4. `busiest_day(con)`: `[date, visits]` with the most visits (earliest on a
   tie), or `None` if nobody ever came.
5. `regulars(con, at_least)`: members with at least that many visits, A–Z.
6. `monthly(con)`: `[month, visits, average minutes (1 decimal)]` per
   month, oldest first.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them (with the
probe's sample visits):

| Call | Result |
|------|--------|
| `visits_per_member()` | `[['Ana', 4], ['Bo', 3], ['Cy', 2], ['Di', 1]]` |
| `first_and_last("Zed")` | `[None, None]` |
| `regulars(3)` | `['Ana', 'Bo']` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

`streak_of(con, member)`: SQL can't do this one easily. Fetch the dates
with SQL and reuse your streak code from assignment 23.

## Reflect

- Why is `HAVING COUNT(*) >= 3` different from `WHERE COUNT(*) >= 3` (which
  is an error)?
- When would you rather add things up in Python than in SQL?

## Hints

<details><summary>Hint 1</summary>

`visits_per_member`: `SELECT member, COUNT(*) AS visits FROM visits GROUP BY
member ORDER BY visits DESC, member`.

</details>

<details><summary>Hint 2</summary>

`first_and_last`: aggregates without `GROUP BY` always return exactly one
row, `(None, None)` if nothing matched: `SELECT MIN(day), MAX(day) FROM
visits WHERE member = ?`.

</details>

<details><summary>Hint 3</summary>

`monthly`: `SELECT substr(day, 1, 7) AS month, COUNT(*), ROUND(AVG(minutes),
1) FROM visits GROUP BY month ORDER BY month`.

</details>
