# 093 · mini-Kiro Today

**Unit 10: Rebuild mini-Kiro, then level it up** · Assignment 93 of 100 · Type: **Extend** · Time: about 120 minutes

## Mission

The Today page only *shows* values. Turn each metric into a **card you
can log from**: +1 for a count, a number box for a number, a toggle for
yes / no. Make it feel instant: the card changes the moment you click,
*before* the server answers, and quietly puts the old value back if the
server says no. A toast says what changed and offers **Undo**, and a
Cards / Cells switch remembers which layout you like.

## What you'll learn

- **Optimistic updates**: show your guess at once, replace it with the
  server's answer, and roll back on failure.
- Undo, using a `before` value the API sends back.
- A component per item (`MetricCard`) that emits events instead of
  calling the API itself.
- Reusing your `useStoredSetting` composable (assignment 79) in a real app.

## Why it matters

Logging is what you do most in Kiro, so it has to feel quick. In
`web/js/views/TodayView.js`, `log()` sends `POST /api/log` and updates the
card from the answer, and a tap on a count shows a toast whose **Undo**
sends the opposite change; the Cards / Cells choice is kept under
`kiro.todayLayout`. Kiro waits for the server before the card changes.
mini-Kiro goes one step further and changes the card at once, which is
what you want when the network is slow, as long as a failed save never
leaves a wrong number on screen.

## The concept

**Optimistic update, in three moves:** guess, then the truth, or roll back.

```javascript
// A "like" button: the same idea, on a different app.
async like(post) {
  const old = post.likes;
  post.likes = old + 1;                       // 1. the guess: show it now
  try {
    const answer = await api("POST", `/api/posts/${post.id}/like`);
    post.likes = answer.likes;                // 2. the truth: the server's number wins
  } catch (error) {
    post.likes = old;                         // 3. roll back
    this.error = `Couldn't like that: ${error.message}`;
  }
}
```

Step 2 matters: if someone liked the post from another device, the server
knows the real total and the page should show it.

**Undo needs the old value.** The page's `old` is a guess too (another
device may have changed it), so ask the server: `POST /api/log` now also
returns `before`, the day's value just before this change. Undo is then
an ordinary `set` back to `before` (`null` clears the day).

**Cards don't call the API.** `MetricCard` gets a `metric` prop and emits
`log(mode, value)`. The page passes that to the store. One door to the
API, and a card you could reuse anywhere.

**Seeing "before the answer" in a test.** The page cases can *hold* a fake
answer: the click happens, the checks look at the page while the request
is still on its way, then a `release` step lets the answer arrive.

## Your tasks

The starter is the finished mini-Kiro from 92, plus your
`useStoredSetting` composable (from 79) in `src/composables/`.

1. **`store.py`**: `log()` also returns `"before"`, the day's value just
   before the change (worked out the same way as `value`). Add a test for
   it to your `tests/test_store.py`.
2. **`src/format.js`**: `shownValue(kind, value)`: `Yes` / `No` for a
   yes / no metric, `0` for an empty count, `–` for an empty number,
   otherwise the number as text. Use it everywhere a value is shown.
3. **`src/stores/day.js`**: add to `useDayStore`:
   - `saving` (an object: `saving[name]` is true while that metric's
     request is on its way) and `toast` (`null` or `{ text, name, before }`);
   - `log(name, mode, value)`: the three moves above. On success the toast
     reads `NAME is now VALUE` (e.g. `Water is now 3`); on failure the
     error reads `Couldn't save NAME: MESSAGE` and there's no toast;
   - `undo()`: hides the toast and sets the metric back to `before`
     (no new toast for the undo itself);
   - the toast hides itself after 5000 ms (`setTimeout`; clear the old
     timer when a new toast arrives).
4. **`src/components/MetricCard.vue`**: an `li.metric-card` (with the class
   `saving` while saving, and the metric's colour as its border) holding
   `.metric-name`, `.metric-value` and:
   - a count: `button.plus` (`+1`, `aria-label` like `Add 1 to Water`),
     emitting `log("add", 1)`;
   - a number: a form with `.number-input` and `button.save`; emits
     `log("set", number)` and empties the box. Blank or not a number:
     emit nothing and show `.hint` reading `Type a number first`;
   - a yes / no: `button.toggle` with `aria-pressed` (`"true"` when the
     value is 1), emitting `log("set", 1)` or `log("set", 0)`.
5. **`src/pages/TodayPage.vue`**:
   - an `ul.metric-list` of `MetricCard`s, with the class `cards` or
     `cells`;
   - a `.layout-switch` group with `button.layout-cards` and
     `button.layout-cells` (`aria-pressed`), the choice kept by
     `useStoredSetting("minikiro.layout", "cards", ...)`; anything else
     stored means `cards`. Cells is a grid of small cards;
   - `.error` (`role="alert"`) and a `.toast` (`role="status"`) with
     `.toast-text` and `button.undo`.

## Done when

All 15 cases in `examples/EXAMPLES.md` pass and your own tests pass.
Three of the cases:

| Case | Result |
|------|--------|
| click Water's `.plus`, before the server answers | Water shows `3`, its card has the class `saving` |
| the server answers 500 | Water is back to `2`, `.error` says `Couldn't save Water: database is locked` |
| click `.undo` after adding one | `POST /api/log` with `"mode":"set","value":2` |

```bash
python3 -m unittest discover -s tests -v      # the API cases
cd starter && npm test                        # the page cases
```

## Stretch goal

Write a Vitest test of your own for the store's rollback,
`src/stores/day.test.js`, run with `npm run test:mine`. Use
`setActivePinia(createPinia())`, fill `store.metrics` by hand, and replace
`globalThis.fetch` with a function that returns
`new Response(JSON.stringify({ error: "no" }), { status: 500 })`.

## Reflect

- Click +1 twice fast and the first request fails. What does the rollback
  put back, and is it right? How would you make it right?
- Why does Undo use `before` from the server instead of the page's own
  `old` value?

## Hints

<details><summary>Hint 1</summary>

In `store.py`, work out `before = day_value(con, metric, date)` *before*
the `INSERT` or `DELETE`, then add it to the dictionary you return.

</details>

<details><summary>Hint 2</summary>

`const metric = this.metrics.find((item) => item.name === name);` gives
the same reactive object the page shows, so `metric.value = ...` updates
the card straight away. Clear `saving[name]` in a `finally` so it's
cleared whether the request worked or not.

</details>

<details><summary>Hint 3</summary>

Keep the timer outside the store's state (`let toastTimer = null;` at the
top of the file): a timer id isn't something the page needs to show.

</details>
