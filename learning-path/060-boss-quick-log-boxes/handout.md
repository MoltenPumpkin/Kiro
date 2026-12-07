# 060 · Boss: Quick-Log Boxes

**Unit 6: Browser foundations** · Assignment 60 of 100 · Type: **Build** (boss level) · Time: about 100 minutes

## Mission

Boss level! Give mini-Kiro a face. Build the row of coloured quick-log
boxes from Kiro's very first version: one box per metric, each with an
icon, its name and today's value. Click a count box and it goes up by one;
click a yes/no box and it flips. It all talks to the real API you built in
assignment 50, and it's tested in a real browser.

## What you'll learn

Nothing brand new. You'll combine everything in this unit:

- HTML, CSS tokens and layout (51-53);
- JavaScript, array methods and modules (54-56);
- the DOM and events (57);
- `fetch` with `await` and `response.ok` (58);
- local dates (59).

## Why it matters

These boxes were Kiro's first top bar. Today's Kiro draws the same thing
with Vue, so unit 7 will rebuild this page as components, and you'll see
how much work Vue saves. Compare your `api()` helper with Kiro's
`web/js/api.js` when you're done.

## The concept

**Building elements in JavaScript.** When the page doesn't know in advance
what to show, create elements:

```javascript
const card = document.createElement("button");
card.className = "card";
card.dataset.planet = "Mars";                  // data-planet="Mars"
card.style.setProperty("--color", "#c1440e");  // a CSS custom property, just for this card
const name = document.createElement("span");
name.textContent = "Mars";                     // textContent, never innerHTML, for data
card.append(name);
document.querySelector("#planets").append(card);
```

Use `textContent` (not `innerHTML`) for anything that came from data: a
metric called `<img src=x onerror=alert(1)>` is then just odd text, not
code (a **cross-site scripting** attack).

**One helper for the API.** Every request needs the same things: the
`X-Kiro` header, JSON, and an error when `!response.ok`. Write it once:

```javascript
async function api(method, url, body) { /* fetch, check, return JSON */ }
```

**Each box remembers its own value** in a variable inside the function that
made it (a **closure**), so its click handler knows whether a yes/no box is
currently on.

## Your tasks

`server.py` serves the page and the API from assignment 50 (with
`storage.py`). `index.html` and most of `styles.css` are done. Write
`starter/app.js`, and the box styles at the end of `styles.css`:

1. **Today** is the `?today=YYYY-MM-DD` in the page's address, if there is
   one, else the local date (assignment 59). Show it in `#today`. If
   `?today=` isn't a real date, show `That's not a date: <text>` in
   `#message` and stop.
2. Fetch `GET /api/metrics`. None? Show `No metrics yet.` in `#message`.
3. For each metric, in order, add to `#boxes` a `<button class="box">` with
   `data-metric` set to its name, containing `<span class="icon">` (the
   name's first letter, in capitals), `<span class="name">` and
   `<span class="value">`. Give it `--color` from this palette, in order:
   `#338ced`, `#e76624`, `#00a888`, `#d28e05`, `#e24d8b`, `#0aac23`,
   `#9887ef`, `#eb6263`.
4. Show today's value from `GET /api/day?metric=...&date=...` (encode the
   name!): count metrics show the number (`0` for none), yes/no (boolean)
   metrics `Yes` or `No`, number metrics the number or `–`.
5. Clicking a **count** box sends `POST /api/log` with `mode: "add"`,
   `value: 1`; clicking a **boolean** box sends `mode: "set"` with `value: 1`
   if it's `No`, or `null` if it's `Yes`. Show the value the server sends
   back. **Number** boxes are `disabled`.
6. Any failed request shows the server's error message in `#message`.
7. CSS: `.box .icon` gets `background: var(--color)`.

Run `python3 server.py`, create a metric or two with `curl` (as in 50), and
open `http://localhost:8060`.

## Done when

All 10 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Found |
|-------|-------|
| Water (count) has 2 today; click it | `.value` goes from `2` to `3` |
| click a yes/no box twice | `Yes`, then `No` |
| open `index.html?today=2026-02-30` | `#message`: `That's not a date: 2026-02-30` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Right-click (the `contextmenu` event) a count box to take one away, the
"undo" from Kiro's top bar. Don't let it go below 0.

## Reflect

- Where did the work of each unit-6 assignment show up in this page?
- Count the lines in `app.js` that only exist to keep the page in step with
  the data. That's the work Vue will do for you.

## Hints

<details><summary>Hint 1</summary>

Order of work: the `api()` helper; reading `?today=` with `new
URLSearchParams(location.search).get("today")`; listing the metrics as plain
text; then the boxes; then clicking.

</details>

<details><summary>Hint 2</summary>

Write `makeBox(metric, index, today)` that builds one box and returns it
with a `show(value)` function that remembers the value and updates the
`.value` text. The click handler calls `api("POST", "/api/log", ...)` and
then `show(answer.value)`.

</details>

<details><summary>Hint 3</summary>

To check `?today=`, test the pattern `/^\d{4}-\d{2}-\d{2}$/`, then build
`new Date(year, month - 1, day)` and check its year, month and day came out
the same (2026-02-30 turns into 2 March).

</details>
