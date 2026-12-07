# 084 · Import Without Duplicates

**Unit 9: Imports, integrations and running for real** · Assignment 84 of 100 · Type: **Build** · Time: about 90 minutes

## Mission

You import your Strava export. A month later you export again (it now has
the old workouts plus new ones) and import it again. A naive importer
doubles every old run. Build an importer that can be run on the same data
any number of times and always ends up right: new workouts are **added**,
known ones are **updated**, nothing is duplicated. And it remembers how
you mapped each kind of workout to a metric, so the second import needs
no clicks.

## What you'll learn

- **Idempotent** operations: doing it twice gives the same result as once.
- **Upsert by external ID**: a `UNIQUE (source, external_id)` constraint,
  and update-or-insert.
- The import flow: **preview**, **map**, **commit**, with remembered
  mapping rules.

## Why it matters

This is the heart of Kiro's importer. `save_activities()` in
`backend/importers.py` looks up each activity by `(source, external_id)`:
found, it's updated; not found, it's inserted; and it counts both.
`activities_preview()` groups the activities by type and fills in each
type's mapping from the rules saved last time (`store.get_rules`), marking
it `"saved"`. Kiro's `metrics` table has the same unique pair.

## The concept

Every workout in an export has an ID from the app that made it (Strava's
`Activity ID`). Store it with the row, next to the source, and let the
database guarantee one row per pair:

```sql
CREATE TABLE books (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    shop TEXT NOT NULL,
    shop_id TEXT NOT NULL,
    UNIQUE (shop, shop_id)
);
```

Then "save" means: look the pair up; update if it's there, insert if not.

```python
def save_book(con, shop, shop_id, title):
    row = con.execute("SELECT id FROM books WHERE shop = ? AND shop_id = ?", (shop, shop_id)).fetchone()
    if row:
        con.execute("UPDATE books SET title = ? WHERE id = ?", (title, row[0]))
        return "updated"
    con.execute("INSERT INTO books (title, shop, shop_id) VALUES (?, ?, ?)", (title, shop, shop_id))
    return "added"
```

(SQLite can also do it in one statement with `INSERT ... ON CONFLICT
(shop, shop_id) DO UPDATE SET ...`, but then you can't easily count
"added" and "updated" separately.)

**Mapping.** An export has types (`Run`, `Ride`, `Swim`). The user decides
where each one goes: `{"Run": {"metric": "running", "field": "distance_km"}}`,
or nowhere (left out, or `"metric": None`). Saving those choices as
**rules** means next time the preview can fill them in.

## Your tasks

In `starter/importer.py` (`set_up` and `field_value` are given):

1. `preview(con, source, activities)`: one entry per activity type:
   `{"type", "count", "first", "last", "mapping", "saved"}`, most common
   type first (then by name). `first`/`last` are the earliest and latest
   dates; `mapping` is the saved rule for that type, or `None`; `saved`
   says whether there was one.
2. `save(con, source, activities, mapping)`: store each activity whose
   type maps to a metric, with the value from `field_value()`. Upsert by
   `(source, external_id)`. Skip it (and count it) if its type isn't
   mapped or the value is `None`. Return `{"added", "updated", "skipped"}`.
3. `save_rules(con, source, mapping)` and `get_rules(con, source)`:
   remember the mapping per source and type (replacing an older rule;
   types with no metric aren't saved), and read it back as a dict.

## Done when

All 12 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Result |
|-------|--------|
| save the 5 sample activities (runs and rides mapped) | `{"added": 4, "updated": 0, "skipped": 1}` |
| save them again | `{"added": 0, "updated": 4, "skipped": 1}`, still 4 rows |
| save, `save_rules`, then `preview` | each mapped type has `"saved": True` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add `forget(con, source)`: delete everything imported from one source
(and its rules), so you can start that import again from scratch.

## Reflect

- Why is the pair `(source, external_id)` unique, and not `external_id`
  on its own?
- What would go wrong if the external ID came from the row's position in
  the file instead of the app?

## Hints

<details><summary>Hint 1</summary>

Group first: `by_type.setdefault(activity["type"], []).append(activity)`,
then sort the groups with `key=lambda item: (-len(item[1]), item[0])`.

</details>

<details><summary>Hint 2</summary>

`mapping.get(activity["type"])` is `None` for an unmapped type; check
`rule.get("metric")` too.

</details>

<details><summary>Hint 3</summary>

`INSERT OR REPLACE INTO rules ...` replaces an older rule with the same
primary key `(source, type)`.

</details>
