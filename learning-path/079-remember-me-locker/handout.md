# 079 · Remember-Me Locker

**Unit 8: Visualization and user experience** · Assignment 79 of 100 · Type: **Extend** · Time: about 60 minutes

## Mission

The settings panel lets you pick a theme, a layout, a text size and
whether to show numbers. Reload the page and... it has forgotten
everything. Give it a **locker**: a `useStoredSetting()` composable that
keeps each setting in `localStorage`, ignores anything broken it finds
there, and a **Reset to defaults** button for when you've made a mess.

## What you'll learn

- A composable that wraps `localStorage`: `useStoredSetting(key, fallback,
  isValid)`.
- Saving with a `watch`, loading once at the start.
- Never trusting stored data: `JSON.parse` in `try`, plus validation.
- Resetting to defaults.

## Why it matters

Small preferences make an app feel like yours. Kiro remembers the Today
page's Cards / Cells choice in this browser; the rebuilt Kiro will
remember more. But stored data can be old, edited by hand, or from a
different version of the app, so code that reads it must survive
anything.

> **How Kiro does it.** `web/js/views/TodayView.js` keeps `LAYOUT_KEY =
> "kiro.todayLayout"`, reads it with `localStorage.getItem(LAYOUT_KEY) ===
> "cells" ? "cells" : "cards"` (anything odd becomes the default), and saves
> it when you switch. Your composable does that for any setting.

## The concept

```javascript
// useStoredNumber.js: a smaller cousin of what you'll build
import { ref, watch } from "vue";

export function useStoredNumber(key, fallback) {
  let start = fallback;
  try {
    const saved = JSON.parse(localStorage.getItem(key));   // null if nothing saved
    if (typeof saved === "number") start = saved;
  } catch {
    // not JSON: keep the fallback
  }
  const value = ref(start);
  watch(value, (now) => localStorage.setItem(key, JSON.stringify(now)));
  return value;
}
```

- Store **JSON**, so numbers come back as numbers and `true` as `true`
  (`localStorage` itself only holds text).
- Each setting gets its own key, with a prefix (`"locker.theme"`) so it
  doesn't clash with other apps on the same site.
- The watch saves every change. Loading happens once, when the component
  calls the composable.
- **Validate** what you load: `isValid(saved)` decides if it's acceptable.

## Your tasks

`src/composables/useStoredSetting.js` loads a saved value, but crashes on
broken data and never saves. `src/components/SettingsPanel.vue` uses it
for four settings. Extend them:

1. `useStoredSetting(key, fallback, isValid = () => true)`:
   - starts with the saved value if it's valid JSON and `isValid(value)` is
     true, else with `fallback`;
   - saves (as JSON) every time the value changes.
2. In `SettingsPanel.vue`, pass a validator for each setting:
   - theme: `"light"`, `"dark"` or `"system"`;
   - layout: `"cards"` or `"cells"`;
   - font size: a whole number from 12 to 24;
   - show numbers: `true` or `false`.
3. Add `<button class="reset">Reset to defaults</button>` that sets all
   four back to their defaults (which also saves them).

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Found |
|-------|-------|
| choose the dark theme | `locker.theme` in storage is `"dark"` |
| saved size `18`, then open the panel | `.preview` has `font-size: 18px` |
| saved theme `"purple"` | the theme is `system` (the default) |

```bash
npm test
```

## Stretch goal

Make the composable notice changes from **other tabs**: listen for the
`storage` event on `window` (it fires when another tab changes
localStorage) and update the value.

## Reflect

- What could put bad data in `localStorage` in real life?
- Why validate in the composable instead of in the template?

## Hints

<details><summary>Hint 1</summary>

```javascript
let start = fallback;
try {
  const text = localStorage.getItem(key);
  if (text !== null) {
    const saved = JSON.parse(text);
    if (isValid(saved)) start = saved;
  }
} catch {
  // broken JSON: keep the fallback
}
```

</details>

<details><summary>Hint 2</summary>

`watch(value, (now) => localStorage.setItem(key, JSON.stringify(now)));`

</details>

<details><summary>Hint 3</summary>

`(value) => Number.isInteger(value) && value >= 12 && value <= 24` for the
size. For Reset, keep a `DEFAULTS` object and copy each one back:
`theme.value = DEFAULTS.theme;` and so on.

</details>
