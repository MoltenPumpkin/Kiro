# 064 · The Computed That Forgot

**Unit 7: Vue 3 with the full toolchain** · Assignment 64 of 100 · Type: **Debug** (3 bugs) · Time: about 65 minutes

## Mission

The snack shop's cart is a mess. The item count is stuck at whatever it was
when the page opened. Go over $20 and, instead of one free sticker, the
cart fills up with dozens of them and Vue complains in the Console. And
type a quantity of 3, press +, and you get 31 bags of crisps. Find the
**3** bugs, and use **Vue DevTools** to watch the data while you do.

## What you'll learn

- `computed`: a value worked out from other reactive values, kept up to
  date and cached.
- `watch`: running code when a value changes, and how to avoid loops.
- Why `v-model` on a number box needs `.number`.
- **Vue DevTools**: inspecting components, their state and their updates.

## Why it matters

Kiro's Today page works out each card (its value, its colour level, whether
it's done) in a `computed`, and reloads data in a `watch` whenever the date
changes or something is saved. Getting either wrong gives exactly today's
symptoms: stale numbers, or an endless loop.

> **How Kiro does it.** In `web/js/views/TodayView.js`, `computed: { cards() {...} }`
> builds the cards and `watch: { date() {...} }` reloads when the date
> changes. In the Composition API those are `const cards = computed(() => ...)`
> and `watch(date, () => ...)`.

## The concept

```javascript
import { computed, ref, watch } from "vue";

const songs = ref([{ title: "Hey", minutes: 3 }]);

const plain = songs.value.length;                  // worked out ONCE: never changes
const count = computed(() => songs.value.length);  // worked out again when songs change
const minutes = computed(() => songs.value.reduce((sum, s) => sum + s.minutes, 0));

watch(minutes, (now, before) => {                  // runs when minutes changes
  console.log(`from ${before} to ${now} minutes`);
});
```

- A **computed** re-runs only when something it read changes, and is read
  with `.value` (no `.value` in templates). Prefer it to a function in the
  template when the work is more than trivial: it's cached.
- A **watch** is for side effects: saving, fetching, changing *other* data.
  If a watcher changes the very thing it watches, it triggers itself:
  check first whether the change is still needed. `{ deep: true }` watches
  inside objects and arrays; `{ immediate: true }` also runs it at the start.
- An `<input type="number">` still gives **text**. `v-model.number` turns
  it into a number. Without it, `"3" + 1` is `"31"`.

**Vue DevTools.** This project has the `vite-plugin-vue-devtools` plugin.
Run `npm run dev`, open the page, and press the small Vue button at the
bottom of the page (or Alt+Shift+D). The **Components** tab shows each
component's state live: a string shows in quotes. The **Timeline** shows
every event and update. (There's also a Vue DevTools browser extension that
does the same.)

## Your tasks

1. `npm install`, `npm run dev`, open the cart and the DevTools panel.
   Click around: watch `items` and the count.
2. Run `npm test` and read the failures.
3. Fix the **3** bugs in `starter/src/components/ShoppingCart.vue`. The
   rule for the gift: exactly one free sticker while the total (before the
   gift) is $20 or more, and none below that.

## Done when

All 10 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Found |
|-------|-------|
| click + on the first item | `.count` goes from `3 items` to `4 items` |
| a cart worth $21 | exactly one `.gift` |
| type 3 in the first quantity, then + | its value is `4` |

```bash
npm test
```

## Stretch goal

Save the cart in `localStorage` with a deep watcher, and load it on start
(assignment 57). Why is this watcher safe when the gift watcher wasn't?

## Reflect

- How did DevTools show bug 3 before you'd read any code?
- When should you use `computed`, and when `watch`?

## Hints

<details><summary>Hint 1</summary>

Look at how `count` and `total` are made. Only one of them is a
`computed`.

</details>

<details><summary>Hint 2</summary>

The gift watcher pushes a gift whenever the total is high enough, even if
there already is one. Each push changes `items`, which runs the watcher
again...

</details>

<details><summary>Hint 3</summary>

In the DevTools Components tab, after typing in a quantity box, the `qty`
shows as `"3"` in quotes: a string.

</details>
