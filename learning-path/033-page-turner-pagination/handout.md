# 033 · Page Turner

**Unit 4: Storing data with SQLite** · Assignment 33 of 100 · Type: **Extend** · Time: about 45 minutes

## Mission

The town library's catalog can list every book, all 2,000 of them at once.
Readers want to filter by author and year, sort the way they like, and turn
pages of 5 books at a time. Add a proper search with **pages** to the
catalog.

## What you'll learn

- `WHERE` with several conditions (`AND`, `>=`, `<=`).
- `ORDER BY` (several columns, `DESC`).
- **Pagination** with `LIMIT` and `OFFSET`.
- Building a query from optional filters, safely.

## Why it matters

Kiro's Entries page shows your entries newest first, a page at a time, with
filters for metric and date. `list_entries` in `backend/store.py` builds its
`WHERE` clause from the filters that were given, with `?` for every value,
then adds `ORDER BY` and `LIMIT ? OFFSET ?`. That's the function you'll write
here.

## The concept

```sql
SELECT title, year FROM books
WHERE author = ? AND year >= ?          -- every condition must be true
ORDER BY year DESC, title               -- newest first; ties by title A-Z
LIMIT 5 OFFSET 10                        -- skip 10 rows, then take 5
```

**Pagination**: page `p` (counting from 1) of `n` items per page is
`LIMIT n OFFSET (p - 1) * n`. Page 3 of 5 skips 10 rows.

**Optional filters.** Build the `WHERE` from a list of conditions and a
list of values that grow together:

```python
conditions, values = [], []
if colour is not None:
    conditions.append("colour = ?")
    values.append(colour)
if min_legs is not None:
    conditions.append("legs >= ?")
    values.append(min_legs)
where = "WHERE " + " AND ".join(conditions) if conditions else ""
sql = f"SELECT name FROM animals {where} ORDER BY name"
con.execute(sql, values)
```

The f-string only joins **fixed pieces of SQL you wrote**; every value still
goes through `?`. Column names can't be placeholders, so to let a user pick
the sort column, check it against an **allowlist** of names you accept:

```python
SORTS = {"name": "name", "legs": "legs DESC, name"}
if sort not in SORTS:
    raise ValueError(f"can't sort by {sort!r}")
```

## Your tasks

`starter/library.py` can add books and list them all. Add:

1. `search(con, author=None, year_from=None, year_to=None, sort="title",
   page=1, per_page=5)`: titles matching every given filter (`year_from`
   and `year_to` are inclusive), sorted by `title` (A–Z), `year` (newest
   first, then title) or `author` (A–Z, then title), one page at a time.
   An unknown sort, or a page or per_page below 1, raises `ValueError`.
2. `page_count(con, per_page=5, author=None)`: how many pages the results
   fill (0 for no books).

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them (with the 12
sample books the probe loads):

| Call | Result |
|------|--------|
| `search(author="Ursula K. Le Guin", sort="year")` | her titles, newest first |
| `search(page=3)` | the 11th and 12th titles A–Z |
| `search(sort="pages")` | `{'error': 'ValueError'}` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a `title_contains` filter with `LIKE`, safely (see assignment 32).

## Reflect

- What happens if two books have the same title and you sort only by title?
  Why does a second sort column matter for paging?
- Why can't a column name be a `?` placeholder?

## Hints

<details><summary>Hint 1</summary>

Follow the "optional filters" pattern above for author, year_from
(`year >= ?`) and year_to (`year <= ?`).

</details>

<details><summary>Hint 2</summary>

`SORTS = {"title": "title", "year": "year DESC, title", "author": "author,
title"}`, then `f"SELECT title FROM books {where} ORDER BY {SORTS[sort]}
LIMIT ? OFFSET ?"` with `values + [per_page, (page - 1) * per_page]`.

</details>

<details><summary>Hint 3</summary>

`page_count`: count the matching rows with `SELECT COUNT(*)`, then round up:
`(count + per_page - 1) // per_page`.

</details>
