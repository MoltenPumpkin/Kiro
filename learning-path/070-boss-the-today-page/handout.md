# 070 · Boss: The Today Page

**Unit 7: Vue 3 with the full toolchain** · Assignment 70 of 100 · Type: **Build** (boss level) · Time: about 120 minutes

## Mission

Boss level! Rebuild Kiro's heart, the **Today page**, as a real Vue
project: one card per metric, each with the right control for its kind,
arrows to move between days, and a popup summing up the day. It talks to
your Python API from assignment 50 through Vite's dev proxy, and when it's
done you'll build it for production and serve it from Python, like a real
deployment.

## What you'll learn

Nothing brand new: this is everything in unit 7 together.

- an npm + Vite project (61) with a dev **proxy** and a production build;
- templates, `ref`, `computed`, `watch` (62-64);
- components with props and events (65-66);
- the popup with slots and Teleport (67);
- a Pinia store (68) and routes with params (69).

## Why it matters

Compare your finished page with `web/js/views/TodayView.js`. Same job,
same API ideas, but yours is split into a store, a page, a card and a
popup, with a production bundle and tests. That's the shape the rebuilt
Kiro will take in unit 10.

> **How Kiro does it.** Kiro's Today page loads `GET /api/overview` in one
> request and logs with `POST /api/log`, the same `mode: "add"` / `"set"`
> idea as your API. Its popups open through `store.js` (`openDay`), and its
> cards are written in the page's own template.

## The concept

**The dev proxy.** `npm run dev` serves the page on port 5173, but the API
runs on port 8070. `vite.config.js` forwards every `/api/...` request:

```javascript
server: { proxy: { "/api": "http://localhost:8070" } },
```

so the page can `fetch("/api/metrics")` as if both were one server.

**Production.** `npm run build` writes plain HTML, CSS and JavaScript into
`dist/`. `server.py` serves `dist/` and the API together on one port, with
no Node needed. Addresses like `/day/2026-12-06` have no file, so the
server answers them with `index.html` and the router takes over.

**Putting it together.** The store owns the data and the API calls; the page
owns which date is showing (from the route); a card only shows one metric
and emits what the user did. Data flows down as props, actions flow up as
events, and everything shared lives in the store:

```text
route (/day/2026-12-06) -> TodayPage -> store.load(date) -> api.js -> /api/...
                              |  props                ^
                              v                       | store.log(...)
                          MetricCard  --- emits "log" ---> TodayPage
```

## Your tasks

The project is in `starter/`. Given: `server.py`, `api.py` and `storage.py`
(the API, on port 8070), `src/api.js` (the `api()` helper from 60),
`src/dates.js` (`localDay`, `isRealDay`, `addDays`, `niceDate`),
`src/components/ModalWindow.vue` (from 67), `src/main.js` and `src/App.vue`.
You write:

1. **`src/stores/day.js`**: a Pinia store `useDayStore` with state
   `metrics` (list), `values` (metric name to the `/api/day` answer),
   `loaded` and `error`, and two actions:
   - `load(date)`: `GET /api/metrics`, then for each metric
     `GET /api/day?metric=NAME&date=DATE` (encode the name);
   - `log(metric, date, mode, value)`: `POST /api/log` with
     `{ metric, date, mode, value }`, storing the answer in `values`.

   Any failure puts its message in `error`.
2. **`src/router.js`**: `createAppRouter(history)` with `/` and `/day/:date`
   (both the Today page), and anything else redirected to `/`.
3. **`src/components/MetricCard.vue`**: props `metric` and `value`; emits
   `log` with `(mode, value)`. A `<article class="card KIND">` (plus `done`
   for a yes/no metric that's done) with `<h3 class="name">`, then:
   - **boolean:** `<button class="mark">`: `Mark done` (sends `set`, 1) or
     `Done` (sends `set`, null);
   - **count:** `<button class="minus">` (`add`, -1; disabled at 0),
     `<span class="value">` (0 for nothing), `<button class="plus">` (`add`, 1);
   - **number:** `<input class="number-input">` holding the value, and Enter or
     `<button class="save">` sends `set` with the typed number, or `null` if
     it's empty. Text that isn't a number shows `<p class="card-error">Type a
     number.</p>` and sends nothing.
4. **`src/pages/TodayPage.vue`**:
   - The date is `route.params.date`, or today. A date that isn't real, or
     is after today, shows only `<p class="message">That's not a day you
     can log: DATE</p>`.
   - Otherwise: `.prev-day` and `.next-day` buttons (go to the day
     before/after; `.next-day` disabled on today), a `.date-title` button
     with `niceDate(date)`, and a `.today-link` RouterLink to `/` when it
     isn't today.
   - One `MetricCard` per metric, `No metrics yet.` (`.message`) when
     there are none, and the store's error in `.message`.
   - Clicking `.date-title` opens a `ModalWindow` titled with the nice date,
     holding `<ul class="summary">` with one line per metric:
     `NAME: VALUE (N entries)` (VALUE as on the card: `Yes`/`No`, the count,
     or the number or `–`).
   - Load the day whenever the date changes.
5. Run it for real (below), then build it.

**Running it:** in one terminal `python3 server.py`; in another
`npm run dev`. Create metrics with `curl` as in assignment 50 (remember the
`X-Kiro: 1` header), then open `http://localhost:5173`. For production:
`npm run build`, stop `npm run dev`, and open `http://localhost:8070`.

## Done when

All 14 cases in `examples/EXAMPLES.md` pass and `tests/CHECKLIST.md` is
ticked. Three of them:

| Steps | Found |
|-------|-------|
| open `/` on 7 December 2026 | `.date-title` is `Monday 7 December 2026`; one card per metric |
| click `.prev-day` | the address is `/day/2026-12-06`; that day is loaded |
| type `lots` in a number card, Enter | `.card-error` is `Type a number.`; no request |

```bash
npm test
```

## Stretch goal

Add the "Cells" layout from Kiro: a toggle that shows every metric as a
small coloured square instead of a card, remembered in `localStorage`.

## Reflect

- Which parts would you test with your own Vitest tests, and which are
  better tested by running the whole thing?
- What did the store make easier? What would have been simpler without it?

## Hints

<details><summary>Hint 1</summary>

Order of work: the router with a placeholder page; the store's `load`,
shown as plain text; then `MetricCard` for one kind at a time; then logging;
then the arrows; the popup last. Check each step in the browser.

</details>

<details><summary>Hint 2</summary>

In `TodayPage.vue`:

```javascript
const today = localDay();
const date = computed(() => route.params.date ?? today);
const valid = computed(() => isRealDay(date.value) && date.value <= today);
watch(date, (value) => { if (valid.value) store.load(value); }, { immediate: true });
```

("YYYY-MM-DD" texts compare correctly with `<=`.)

</details>

<details><summary>Hint 3</summary>

In `MetricCard.vue`, keep the number box in its own `ref` (a draft), and
copy the `value` prop into it with a `watch` (`immediate: true`), so a new
value from the server replaces the draft.

</details>
