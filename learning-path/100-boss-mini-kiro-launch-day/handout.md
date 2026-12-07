# 100 · Boss: mini-Kiro Launch Day

**Unit 10: Rebuild mini-Kiro, then level it up** · Assignment 100 of 100 · Type: **Build** · Time: about 120 minutes

## Mission

Launch day. mini-Kiro has Today, Metrics and Insights, tests at every
level, shields, migrations, speed and backups. It's missing the page
every tracker needs when something goes wrong: **Entries**, a list of
everything you've logged that you can filter, delete from and download
as **CSV**. Build it, then get the whole app through its launch checks:
an **accessibility audit** of every page in a real browser, and every one
of your own test suites green.

## What you'll learn

- Putting it all together: a feature through every layer, by yourself.
- Writing CSV properly with Python's `csv` module, and serving a download
  (`Content-Disposition`).
- Accessible tables: `<caption>`, `<th scope="col">`, and buttons whose
  names say what they act on.
- Auditing accessibility, and what an automated audit can't see.

## Why it matters

Kiro's Entries view (`web/js/views/EntriesView.js`) lists and edits every
entry, and `backend/api.py` serves `GET /api/entries` and
`GET /api/export.csv`, the same two ideas you're building. Launching
means more than "it works on my machine": it means anyone can use it, in
any way they use a computer, and you can prove nothing is broken.

## The concept

**CSV the safe way.** Never join strings with commas yourself: a value
with a comma or a quote in it breaks the file. The `csv` module quotes
what needs quoting:

```python
# A shopping list exported as CSV.
out = io.StringIO()
writer = csv.writer(out, lineterminator="\n")
writer.writerow(["item", "note"])
writer.writerow(["Milk", 'the "good" one, 2 pints'])   # -> Milk,"the ""good"" one, 2 pints"
text = out.getvalue()
```

**A download** is an ordinary answer with one more header:
`Content-Disposition: attachment; filename="shopping.csv"`. In the page,
`<a href="/api/export.csv" download>` saves it instead of showing it.

**An accessible table:**

```html
<table>
  <caption>Orders, newest first</caption>
  <thead><tr><th scope="col">Date</th><th scope="col">Total</th></tr></thead>
  <tbody><tr><td>1 May</td><td>£12</td></tr></tbody>
</table>
```

The caption names the table; `th` cells tell a screen reader which
column each value is in. A row's button needs a name that makes sense on
its own: "Delete", ten times over, doesn't; "Delete Water on Monday 7
December 2026" does.

**What an audit is.** `tests/audit.js` checks what a program can check:
every control has a name, headings don't skip levels, tables have
captions, text has enough contrast, and so on. It can't tell whether the
app *makes sense* with a keyboard or a screen reader: that's
`CHECKLIST.md`, and you.

## Your tasks

Work in `starter/` (mini-Kiro after 99).

1. **`store.py`**:
   - `list_entries(con, metric=None, start=None, end=None)`: entries newest
     first (`date DESC, id DESC`) as `{"id", "metric", "date", "value"}`.
     An unknown metric is a `LookupError`; dates go through `clean_date`;
     `start` after `end` is `ValueError("from must not be after to")`.
   - `delete_entry(con, entry_id)`: `{"deleted": id}`, or `LookupError`
     (`no entry ID`).
   - `export_csv(con)`: `metric,kind,date,value`, in the metrics' order,
     then oldest first; whole numbers without `.0` (`2`, but `7.5`).
2. **`server.py`**: `GET /api/entries` (query `metric`, `from`, `to`),
   `DELETE /api/entries/<id>` (digits only), and `GET /api/export.csv`
   answering `text/csv; charset=utf-8` with
   `Content-Disposition: attachment; filename="minikiro.csv"`.
3. **`src/stores/entries.js`** and **`src/pages/EntriesPage.vue`** at
   `/entries` (loaded lazily), with an `Entries` link in the nav between
   Insights and Metrics:
   - an `h2` `Entries`; filters `#entry-metric` (first option
     `All metrics`, value `""`), `#entry-from` and `#entry-to`
     (`type="date"`), each with a label; only the filters that are set go
     in the request (`/api/entries?metric=Water&from=...`);
   - `a.export` to `/api/export.csv` with `download`;
   - `table.entries` with the caption `Entries, newest first`, column
     headers, and a `tr.entry` per entry: `.entry-date` (like `Monday 7
     December 2026`), `.entry-metric`, `.entry-value` (shown like Today
     shows it) and `button.delete-entry` labelled
     `Delete METRIC on DATE`;
   - Delete asks first (`ModalWindow` titled `Delete this entry?`, with
     `.cancel` and `.confirm-delete`);
   - `.message` `Nothing logged here yet.` when there are none, and
     `.error` (`role="alert"`) when loading fails.
4. **Launch checks**: run the audit cases and fix what they find, in any
   page. Every page has an `h2` saying what it is (Insights has none
   yet), and every page must fit a 360 px wide screen.
5. **Tests**: Python tests for the entries and the CSV (read it back with
   `csv.reader`), a Vitest test, and an e2e test that deletes an entry.
   All four of your suites pass.
6. Tick off `tests/CHECKLIST.md`.

## Done when

All 20 cases in `examples/EXAMPLES.md` pass, your suites pass, and the
checklist is ticked. Three of the cases:

| Case | Result |
|------|--------|
| `GET /api/export.csv` | `text/csv`, `attachment; filename="minikiro.csv"`, one row per entry |
| audit `/entries` | heading `Entries`, `issues: []`, fits a phone |
| choose Water in `#entry-metric` | `GET /api/entries?metric=Water` |

```bash
python3 -m unittest discover -s tests -v      # the API cases, the audit and your suites (slow)
cd starter && npm test                        # the page cases
```

## Stretch goal

Make the Entries table editable: click a value to change it in place
(`PATCH /api/entries/<id>`), with Enter to save and Escape to cancel,
announced to screen readers. Then run Lighthouse (in Chrome's DevTools)
on every page and compare its accessibility report with `audit.js`.

## Reflect

- You've rebuilt a real app from nothing. Which layer would you change
  first if you started again, and why?
- Which of your tests have caught a real mistake of yours? Which never
  will?
- Look back at assignment 1. What would you tell yourself then?

## Hints

<details><summary>Hint 1</summary>

Build the `WHERE` from parts: start with empty lists `where` and `args`,
append `"metric = ?"` and the name only if a metric is given, and so on,
then `" AND ".join(where)`.

</details>

<details><summary>Hint 2</summary>

A route can't return JSON for the CSV. Give `server.py` a small class
for "a file to download" (body, type, filename), return it from the
route, and in `run()` send it with `send_body` and the extra header
instead of `send_json`.

</details>

<details><summary>Hint 3</summary>

If the phone check fails on every page, the culprit is shared: with four
links, the header is too wide for 360 px. `flex-wrap: wrap` on the header
and its nav lets them take two lines. The Metrics page's rows need the
same: a name and six controls don't fit on one line of a phone.

</details>
