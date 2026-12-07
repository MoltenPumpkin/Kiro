# 057 · Click the Cookie

**Unit 6: Browser foundations** · Assignment 57 of 100 · Type: **Build** · Time: about 55 minutes

## Mission

Build a cookie clicker! Click the big cookie to bake cookies. Save up ten
to buy a grandma, who makes every click bake one more cookie. Each grandma
costs double the last. And because nobody wants to lose their cookies,
the game remembers where you were when you come back. Along the way you'll
install the tool that tests web pages in a real browser.

## What you'll learn

- The **DOM**: the page as objects JavaScript can read and change.
- `document.querySelector`, `textContent`, `disabled`.
- **Events**: `addEventListener("click", ...)`.
- Keeping **state** in one object and redrawing from it.
- `localStorage`: data the browser keeps between visits.
- Browser tests with **Playwright**.

## Why it matters

Kiro's original top bar was exactly this: buttons that change a number
when clicked. Vue (unit 7) will do the redrawing for you, but underneath it
calls the same DOM functions, and Kiro keeps some settings (like the
Cards/Cells view) in `localStorage`, just as your game keeps its cookies.

## The concept

When the browser reads HTML it builds the **DOM** (Document Object Model):
one JavaScript object per element. Find them with CSS selectors and change
them:

```javascript
const lamp = document.querySelector("#lamp");     // the element with id="lamp"
const label = document.querySelector("#label");
let on = false;

lamp.addEventListener("click", () => {            // run this on every click
    on = !on;
    label.textContent = on ? "The lamp is on" : "The lamp is off";
    lamp.disabled = false;                        // true greys a button out
});
```

**State, then draw.** Keep everything the page shows in one object, change
the object, then call one `draw()` that updates every element from it. The
page can never show something the state doesn't say.

**localStorage** keeps text per website, even after the tab is closed:

```javascript
localStorage.setItem("lamp", JSON.stringify({ on: true }));
const saved = JSON.parse(localStorage.getItem("lamp"));   // { on: true }
```

`getItem` gives `null` if nothing was saved, and `JSON.parse` throws on
garbage, so check what you load. `saved?.on` is "`saved.on`, or
`undefined` if `saved` is `null`" (**optional chaining**).

A script with `type="module"` must come from a web server, not a file you
double-click, so serve the folder: `python3 -m http.server 8057` and open
`http://localhost:8057`.

**Install the browser checks once.** From now on, some checks open your
page in a real browser (Chromium) with **Playwright**, click things and read
the page. Install it like this (it's about 150 MB):

```bash
python3 -m pip install playwright==1.63.0
```

```bash
python3 -m playwright install chromium
```

## Your tasks

The page (`index.html`, `style.css`) is done. Write `starter/cookie.js`:

1. Keep the state in one object: `{ cookies: 0, perClick: 1, cost: 10 }`.
2. `draw()`: `#count` shows `1 cookie` or `N cookies`; `#per-click` shows
   `+N per click`; `#upgrade` says `Buy a grandma (cost N)` and is disabled
   while you can't afford it.
3. Clicking `#cookie` adds `perClick` cookies.
4. Clicking `#upgrade` (when you can afford it) spends `cost`, adds 1 to
   `perClick` and doubles `cost`.
5. `#reset` goes back to the start.
6. Save the state in `localStorage` under `"cookie-game"` after every change,
   and load it when the page opens. Saved data that isn't a sensible state
   (not JSON, negative cookies, ...) is ignored.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Found |
|-------|-------|
| click `#cookie` once | `#count` is `1 cookie` |
| click 10 times, then `#upgrade`, then `#cookie` | `#count` is `2 cookies` |
| save `"lots"` in localStorage, reload | `#count` is `0 cookies` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Show a little `+N` that floats up from the cookie on every click and
disappears after a second (create an element, remove it with
`setTimeout`).

## Reflect

- What would go wrong if the click handler changed `#count` directly
  instead of the state?
- Who can read what you put in `localStorage`?

## Hints

<details><summary>Hint 1</summary>

Start with `const state = { cookies: 0, perClick: 1, cost: 10 };`, a
`draw()` that sets `#count`'s `textContent`, and one click listener. Get
that working before the rest.

</details>

<details><summary>Hint 2</summary>

`upgrade.disabled = state.cookies < state.cost;` in `draw()`. In the upgrade
listener, `return` early if you can't afford it.

</details>

<details><summary>Hint 3</summary>

Loading: inside `try`, `const saved = JSON.parse(localStorage.getItem("cookie-game"));`,
then check `Number.isInteger(saved?.cookies) && saved.cookies >= 0` (and
the same idea for `perClick` and `cost`). In `catch` (or if a check fails),
use a fresh start.

</details>
