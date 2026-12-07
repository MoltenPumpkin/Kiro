# 080 · Boss: The Insights Heatmap

**Unit 8: Visualization and user experience** · Assignment 80 of 100 · Type: **Build** (boss level) · Time: about 120 minutes

## Mission

Boss level! Build mini-Kiro's **Insights page**: pick a metric, and see a
whole year of it as a heatmap, with four stat tiles above it (total, days
logged, best streak, average). Click any day to see its value in a popup,
step back through the years, and switch the numbers on or off: a choice
the page remembers. It runs against your Python API, and it works with a
keyboard and a screen reader too.

## What you'll learn

Nothing brand new: this is unit 8 together, on top of unit 7.

- the year quilt and its heat levels (71-72);
- dates and their traps (73), clickable days instead of hover-only (74);
- accessible buttons and labels (76) that fit a phone (77);
- a remembered setting (79), the popup from 67 and the API from 50.

## Why it matters

This is Kiro's Insights view, rebuilt in the shape the new Kiro will have.
Compare yours with the real one when you're done: the numbers should
match for the same data.

> **How Kiro does it.** `web/js/views/InsightsView.js` loads a year with
> `GET /api/heatmap` and shows `Heatmap.js` (the quilt) and stat tiles
> worked out from the same data; clicking a square opens the day popup
> through `store.js`.

## The concept

**One request, many views.** The page asks for the year once:

```text
GET /api/year?metric=Water&year=2026
-> {"metric": "Water", "year": 2026, "days": {"2026-01-03": 2, "2026-01-04": 5, ...}}
```

and every part of the page is worked out from `days`: the heat levels,
the tiles, the popup. Nothing is fetched twice, and everything agrees.

**Pure functions for the maths.** Keep the numbers in `src/stats.js`, with
no Vue in it, so you can test them on their own. A streak, for example,
walks the days in order:

```javascript
// The longest run of days in a row in `dates` (sorted "YYYY-MM-DD" texts).
let best = 0, run = 0, previous = null;
for (const date of dates) {
  run = previous !== null && addDays(previous, 1) === date ? run + 1 : 1;
  best = Math.max(best, run);
  previous = date;
}
```

**Components that only show things.** `StatTiles` and `YearHeatmap` get
`days` as a prop and emit what the user does (`pick`); the page owns the
data, the requests and the popup. Same pattern as 70, without a store this
time: one page needs nothing shared.

## Your tasks

The project is in `starter/`. Given: `api.py` (from 50, plus a new
`GET /api/year` route), `storage.py`, `server.py` (port 8080),
`src/api.js`, `src/dates.js`, `src/quilt.js` and `src/heat.js` (71-72),
`src/components/ModalWindow.vue` (67), `src/composables/useStoredSetting.js`
(79), `src/App.vue` and `src/main.js`. You write:

1. **`src/stats.js`**: `yearStats(days)` returns
   `{ total, daysLogged, bestStreak, average }`. A day counts when its value
   is a number above 0. `total` is rounded to 2 decimals, `average`
   (total / days logged) to 1, and is 0 when nothing is logged. A key that
   isn't a real date: `RangeError`.
2. **`src/components/StatTiles.vue`**: a `days` prop; four `.tile`s, each
   with a `.tile-value` and a `.tile-label` (`Total`, `Days logged`,
   `Best streak`, `Average`). The streak reads `1 day` or `N days`.
3. **`src/components/YearHeatmap.vue`**: props `year`, `days`, `color`
   (default `#338ced`), `showNumbers` (default false). Your quilt from 72,
   but each date is a `<button class="day lN" :data-date="...">` with an
   `aria-label` and `title` of `DATE: VALUE` (or `DATE: nothing`). It emits
   `pick` with the date when clicked. With `showNumbers`, a button shows
   its value (if above 0). Blank squares stay `<span class="day blank">`.
   Keep the `.legend` with its 5 `.swatch`es.
4. **`src/pages/InsightsPage.vue`** (prop `year`, default this year):
   - on mount, `GET /api/metrics`; fill `<select id="metric">` (an option
     per metric) and pick the first; no metrics: `<p class="message">No
     metrics yet.</p>`;
   - whenever the metric or year changes, `GET /api/year?metric=NAME&year=YEAR`
     (encode the name); a failure shows `<p class="error">` with the
     server's message;
   - `.prev-year`, `.year` (the number) and `.next-year` (disabled at this
     year);
   - `#show-numbers`, a checkbox kept with
     `useStoredSetting("insights.showNumbers", false, ...)`;
   - `StatTiles` and `YearHeatmap`; picking a day opens `ModalWindow`,
     titled with `niceDate(date)`, holding `<p class="picked-value">`:
     `Water: 3` or `Nothing logged for Water.`
5. One test of your own for `yearStats` in `src/__tests__/` (`npm run test:mine`).
6. Run it for real: `python3 server.py` and `npm run dev`; log some days
   with curl (see the top of `api.py`), then watch the heatmap fill in.

## Done when

All 16 cases in `examples/EXAMPLES.md` pass, and the page works against
the real API. Three of the cases:

| Case | Found |
|------|-------|
| `yearStats` of 2, 3, 1 on 1-3 Dec and 4 on 5 Dec | total 10, 4 days, streak 3, average 2.5 |
| clicking 6 December (value 3) | popup `Sunday 6 December 2026`, `Water: 3` |
| the year request answers 404 | `.error` is `no metric called 'Gone'` |

```bash
npm test
```

## Stretch goal

Add a "This month" row of tiles next to the year ones, and make the arrow
keys move between days in the heatmap like the Lights Out board (76).

## Reflect

- Which parts of the page could you reuse for the rebuilt Kiro as they
  are, and which would need changing?
- What would you test next if this were a real product?

## Hints

<details><summary>Hint 1</summary>

Load the year with a watch that waits for a metric:

```javascript
watch([metric, shownYear], async ([name, year]) => {
  if (!name) return;
  ...
});
```

</details>

<details><summary>Hint 2</summary>

`new Date().getFullYear()` is this year; the checks fake the date, so use
it rather than a fixed number. `default: () => new Date().getFullYear()`
works for the prop.

</details>

<details><summary>Hint 3</summary>

For the streak, sort the logged dates first
(`Object.keys(days).filter(...).sort()`), then walk them with `addDays`
from `dates.js` as in the concept.

</details>
