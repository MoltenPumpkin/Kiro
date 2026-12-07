# 092 · mini-Kiro Metrics

**Unit 10: Rebuild mini-Kiro, then level it up** · Assignment 92 of 100 · Type: **Extend** · Time: about 110 minutes

## Mission

mini-Kiro can show metrics, but the only way to make one is curl. Give
it a **Metrics page**: add a metric, rename it, change its colour, move it
up and down the list, and delete it (after asking). That's one feature
cut through every layer: SQL, `store.py`, the API, a Pinia store and a
page, plus tests for the parts that are easy to get wrong.

## What you'll learn

- **End-to-end feature work**: adding the same feature to each layer, from
  the bottom up.
- `PATCH` and `DELETE` routes with a name in the path, and decoding it.
- Renaming a primary key safely with `ON UPDATE CASCADE`.
- A Pinia store with actions that keep the page and the server in step.

## Why it matters

Kiro's Metrics view (`web/js/views/MetricsView.js` and
`components/MetricEditor.js`) does all of this, and `backend/api.py` has
the matching routes. Real feature work almost always looks like this: a
small change in every layer, each one testable on its own.

## The concept

**Bottom up.** Build each layer on the one below, checking as you go:

```text
1. store.py      update_metric(), reorder(), delete_metric()    → test with unittest
2. server.py     PATCH/DELETE /api/metrics/<name>, POST .../order  → try with curl
3. stores/metrics.js   load, create, update, move, remove       → the page's only door to the API
4. pages/MetricsPage.vue + a route + a nav link                 → try it in the browser
```

**Names in paths.** `Deep sleep` travels as `/api/metrics/Deep%20sleep`
(`encodeURIComponent` in the browser). The route pattern captures it
still encoded, so decode it with `unquote()` before using it.

```python
@route("PATCH", "/api/metrics/(?P<name>[^/]+)")
def patch_metric(request, name):
    return 200, store.update_metric(request.con, unquote(name), request.json())
```

**Renaming a key.** `entries.metric` points at `metrics.name`. With
`ON UPDATE CASCADE` (and `PRAGMA foreign_keys = ON`, which `db.connect`
sets), one `UPDATE metrics SET name = ...` renames the metric *and* moves
all its entries. `ON DELETE CASCADE` does the same for deleting.

**Reordering** sends the whole new order, not "move up": the server
checks it lists every metric once, then sets `position` 0, 1, 2... That's
simpler than moving one item and can't leave two metrics on the same
position.

**One door to the API.** The page calls the store; only the store calls
`api()`. A helper that runs a request and keeps any error message means
every action handles failure the same way:

```javascript
async attempt(work) {
  this.error = "";
  try { await work(); return true; }
  catch (error) { this.error = error.message; return false; }
},
```

## Your tasks

The starter is the finished mini-Kiro from 91, plus `ModalWindow.vue`
(from 67) in `src/components/`. Add:

1. **`store.py`**:
   - `update_metric(con, name, changes)`: `changes` may have `name` and
     `color` (anything else: `ValueError("only name and color can change")`);
     a new name is checked and must not be another metric's, in any
     capitals. Returns the updated metric.
   - `reorder(con, names)`: every metric exactly once, else
     `ValueError("names must list every metric exactly once")`. Returns
     the list.
   - `delete_metric(con, name)`: returns `{"deleted": name}`.
   - Unknown names: `LookupError` (via `get_metric`).
2. **`server.py`**: `POST /api/metrics/order` (`{"names": [...]}`),
   `PATCH /api/metrics/<name>` and `DELETE /api/metrics/<name>`. Put the
   `order` route **before** the `<name>` ones (why?).
3. **`tests/test_store.py`** in your project: at least three tests for
   these functions (`python3 -m unittest discover -s tests` from
   `starter/`), using `db.connect(":memory:")`.
4. **`src/stores/metrics.js`**: `useMetricsStore` with `metrics`, `loaded`,
   `error` and actions `load()`, `create(fields)`, `update(name, changes)`,
   `move(name, step)` (step -1 or 1) and `remove(name)`; each returns
   `true` if it worked.
5. **`src/pages/MetricsPage.vue`** at `/metrics`, with a `Metrics` link in
   the nav:
   - a form: `#new-name`, `#new-kind` (count, number, boolean),
     `#new-color` (`type="color"`) and a submit button `.add`; the name is
     trimmed, and the form clears after a success;
   - an `li.metric-item` per metric: a colour input `.color`,
     `.metric-name`, `.metric-kind` (`Count`, `Number`, `Yes / no`), and
     buttons `.rename`, `.up` (disabled for the first), `.down` (disabled
     for the last) and `.delete`, each with an `aria-label` naming the
     metric;
   - `.rename` swaps the name for `.rename-input` and a `.save` button;
   - `.delete` opens `ModalWindow` titled `Delete NAME?` with `.cancel`
     and `.confirm-delete`;
   - `.error` (with `role="alert"`) shows the store's error.

## Done when

All 15 cases in `examples/EXAMPLES.md` pass and your own tests pass.
Three of the cases:

| Case | Result |
|------|--------|
| rename Water to Glasses after logging 2, then add 1 | Glasses is at `3.0` |
| order `["Sleep", "Water"]` with three metrics | `400` |
| click Sleep's `.up` | `POST /api/metrics/order` with Water, Sleep, Steps |

```bash
python3 -m unittest discover -s tests -v      # the API cases
cd starter && npm test                        # the page cases
```

## Stretch goal

Drag and drop to reorder (the `draggable` attribute and `dragstart` /
`drop` events), keeping the buttons for keyboard users.

## Reflect

- Why must `/api/metrics/order` come before `/api/metrics/(?P<name>...)`?
- Which layer did you test most, and why is that the right one?

## Hints

<details><summary>Hint 1</summary>

```python
taken = con.execute("SELECT 1 FROM metrics WHERE name = ? COLLATE NOCASE AND name != ?",
                    (new, name)).fetchone()
```

lets a metric be renamed to itself in other capitals (`Water` to `WATER`).

</details>

<details><summary>Hint 2</summary>

`move(name, step)`: copy the names, swap the two neighbours
(`[names[a], names[b]] = [names[b], names[a]]`), then `POST` the whole
list and keep the answer as the new `metrics`.

</details>

<details><summary>Hint 3</summary>

In the page, keep `editing` (the name being renamed) and `deleting` (the
name waiting for "Delete?") as refs; `v-if="editing === metric.name"`
picks which template a row shows.

</details>
