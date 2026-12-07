# 074 · The Tooltip That Wouldn't Leave

**Unit 8: Visualization and user experience** · Assignment 74 of 100 · Type: **Debug** (3 bugs) · Time: about 70 minutes

## Mission

One tooltip serves the whole page: hover anything with a `data-tip` and a
little label pops up. Except it never goes away. Hovering the bold word
inside a button shows nothing. And turn tooltips off and on again, and every
hover now counts twice: something is still listening after it should have
gone. This one was a real Kiro bug. Find all **3**.

## What you'll learn

- **Lifecycle hooks**: `onMounted` and `onUnmounted`, and cleaning up after
  yourself.
- **Event delegation**: one listener on `document` for many elements, using
  `event.target.closest(...)`.
- Which mouse events bubble (`mouseover`, `mouseout`) and which don't
  (`mouseenter`, `mouseleave`).
- Why `removeEventListener` needs the *same* function you added.

## Why it matters

A year heatmap has 365 squares. Giving each its own listeners is slow;
one listener on the page that works out which square the mouse is over is
fast and simple. But a listener on `document` outlives your component
unless you remove it, and leaked listeners pile up every time a component
comes and goes.

> **How Kiro does it.** `web/js/components/Tooltip.js` listens on
> `document` for `mouseover`, `focusin`, `mouseout` and more, finds the
> element with `event.target.closest?.("[data-tip]")`, keeps every handler
> in `this.listeners`, and removes exactly those in `unmounted()`. Its
> comment about a tooltip "stuck on screen" is the story of a real bug.

## The concept

**Delegation.** Events **bubble**: a `mouseover` on a `<b>` inside a
`<button>` is also seen by the button, the page and `document`. One
listener on `document` can handle them all:

```javascript
function onOver(event) {
  const owner = event.target.closest("[data-tip]");   // the target, or its nearest parent with data-tip
  if (owner) show(owner.dataset.tip);
}
document.addEventListener("mouseover", onOver);
```

`event.target` is the innermost element (the `<b>`), which usually has no
`data-tip` itself; `closest` walks up to the one that does.

**Not every event bubbles.** `mouseover` / `mouseout` do. `mouseenter` /
`mouseleave` don't: a `mouseleave` listener on `document` only hears the
mouse leaving the whole page. For delegation, use the bubbling pair.

**Cleaning up.** `removeEventListener` must be given the very same function
that was added. A new arrow function, even with identical code, is a
different function, so nothing is removed:

```javascript
onMounted(() => document.addEventListener("keydown", onKey));
onUnmounted(() => document.removeEventListener("keydown", onKey));   // same onKey: removed
// document.removeEventListener("keydown", (e) => onKey(e));          // a new function: nothing removed!
```

## Your tasks

1. `npm install`, `npm run dev`. Hover the buttons, hover the bold "Run",
   move away, and toggle "Tooltips on" a few times while watching the
   counter.
2. Run `npm test`.
3. Fix the **3** bugs in `src/components/HoverTip.vue`. (`src/tipLog.js`
   and `App.vue` are fine: the counter just counts every time a tooltip is
   shown.)

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Found |
|-------|-------|
| hover `.t1`, then move off it | no `.tooltip` |
| hover the `<b>` inside `.t2` | `.tooltip` shows `Run` / `5 km` |
| tooltips off, on, then hover `.t1` once | the counter says `1` |

```bash
npm test
```

## Stretch goal

Make the tooltip disappear when its element disappears from the page
(a list redraws while you hover): while it shows, check every 200 ms with
`setInterval` that `owner.isConnected`, and clear the interval in
`onUnmounted`.

## Reflect

- How could you have spotted the leaked listeners with the browser's
  developer tools?
- Why is one listener on `document` better than 365 listeners, one per
  square?

## Hints

<details><summary>Hint 1</summary>

Which element has the `data-tip` when you hover the `<b>`? Use
`event.target.closest("[data-tip]")`.

</details>

<details><summary>Hint 2</summary>

Does `mouseleave` bubble up to `document`? Which event does?

</details>

<details><summary>Hint 3</summary>

Look at what `onUnmounted` passes to `removeEventListener`.

</details>
