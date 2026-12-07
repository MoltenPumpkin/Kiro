# 094 · mini-Kiro Insights Bug Hunt

**Unit 10: Rebuild mini-Kiro, then level it up** · Assignment 94 of 100 · Type: **Debug** · Time: about 110 minutes

## Mission

mini-Kiro has grown an **Insights page**: pick a metric, see its year as
stat tiles and a heatmap (your work from assignment 80, moved in), served
by a new `GET /api/year`. It looks fine on the developer's laptop. Then
the bug reports arrive: *"my water total is in the thousands"*, *"New
Year's Eve vanished"*, *"in Auckland every day is off by one"*, *"I logged
one glass and the square is empty"*. Find the **4 bugs**, fix them, and
pin each one down with a test so it can't come back.

## What you'll learn

- Debugging across layers: is it the SQL, the API, or the page?
- Half-open ranges (`>= start AND < end`) and why the end is the day *after*.
- Why `toISOString()` is the wrong way to name a local day.
- Writing a **regression test**: one that fails with the bug and passes
  without it.

## Why it matters

Kiro's Insights view draws a year with `web/js/components/Heatmap.js`
from data that `GET /api/overview` in `backend/api.py` sends, and
`web/js/util.js` builds its date text from `getFullYear()`,
`getMonth()` and `getDate()`, not from `toISOString()`, for exactly the
reason in bug 3. Bugs like these are the classic kind: everything works
where the developer lives, with the data the developer has, until
someone in another time zone or with a second metric tries it.

## The concept

**Narrow it down.** A wrong number on screen came from somewhere. Ask each
layer in turn:

```bash
# 1. the database: is the data right?
sqlite3 minikiro.db "SELECT metric, date, value FROM entries WHERE date = '2026-03-01'"
# 2. the API: is its answer right?
curl -s 'http://localhost:8100/api/year?metric=Water&year=2026'
# 3. the page: does it show the answer right?  (Vue DevTools: the component's props)
```

The first layer that's wrong holds the bug.

**Time zones in a test.** Your laptop has one time zone; the bug may need
another. Node reads `process.env.TZ` each time it works out a local time:

```javascript
// A different example: the weekday of a date, seen from Tokyo.
process.env.TZ = "Asia/Tokyo";
console.log(new Date(Date.UTC(2026, 0, 1, 20)).getDay());   // 5: it's already Friday there
```

**A regression test** is written *before* the fix: run it, watch it fail
for the reason in the bug report, fix the code, watch it pass. Now the
bug can't sneak back in.

## Your tasks

1. Run the checks (both commands below) and read the failing cases.
2. Find and fix the 4 bugs: two in `store.py`, two in `src/`. The rest of
   the code is correct; you don't need to change `server.py`, the
   components or the page.
3. For each bug, add a regression test to the project:
   - the two API bugs: a `Year` class in `starter/tests/test_store.py`
     (`python3 -m unittest discover -s tests` from `starter/`);
   - the two page bugs: `starter/src/__tests__/insights.test.js`
     (`npm run test:mine`).
4. Write each bug down: where it was, what it did, and how you fixed it.

## Done when

All 14 cases in `examples/EXAMPLES.md` pass and your four regression
tests pass. Three of the cases:

| Case | Result |
|------|--------|
| Water 2 + 3 and Steps 4000 on 1 March | Water's 1 March is `5.0` |
| Water on 2026-12-31 | it's in 2026's days |
| a value of 1 when the top is 9 | the square has the class `l1` |

```bash
python3 -m unittest discover -s tests -v      # the API cases
cd starter && npm test                        # the page cases
```

## Stretch goal

Add a **Current streak** tile: the run of logged days ending today (or
yesterday, if today has nothing yet). Write its tests first, including
one that crosses the end of a month.

## Reflect

- Which bug would you never have found without someone in another time
  zone? How could you have caught it yourself?
- Two bugs only showed up with *more* data (a second metric, a last day).
  What does that say about the data you test with?

## Hints

<details><summary>Hint 1</summary>

Compare the two SQL queries in `year()` side by side, word by word.
One of them is missing something the other has.

</details>

<details><summary>Hint 2</summary>

`date < '2026-12-31'` is false for `'2026-12-31'`. What should the end of
2026 be, if the test stays `<`?

</details>

<details><summary>Hint 3</summary>

In `src/`, look for a function that turns a `Date` into text, and for the
rounding call in `heat.js`: `Math.floor(0.44)` is 0.

</details>
