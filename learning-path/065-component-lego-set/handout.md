# 065 · Component Lego Set

**Unit 7: Vue 3 with the full toolchain** · Assignment 65 of 100 · Type: **Build** · Time: about 65 minutes

## Mission

Build a set of snap-together bricks. `BrickBadge.vue` draws one little
brick with studs on top. `BrickCard.vue` uses a badge to show a brick from
your collection, with its name and how many you own. Then do what
professional Vue developers do: write your own tests that **mount** your
components and check what they show.

## What you'll learn

- Components that take **props** (`defineProps`): types, required props,
  defaults and validators.
- Using one component inside another, and passing props down.
- Testing components with **Vitest** and **Vue Test Utils**: `mount`,
  `find`, `text()`, `setProps`.

## Why it matters

Props are how a parent hands data to a child; most of Kiro is made of small
components like this. And until now, only the course's checks tested your
Vue code. From today you write tests for your own components, as for your
Python code in unit 3.

> **How Kiro does it.** Kiro's `web/js/components/AppIcon.js` takes
> `props: { name: { type: String, required: true }, size: ... }`, the same
> idea as `defineProps`. Kiro has no component tests at all: this is
> something the rebuilt Kiro adds (assignment 95).

## The concept

```vue
<!-- StarRating.vue -->
<script setup>
const props = defineProps({
  stars: {
    type: Number,
    default: 3,
    validator: (value) => value >= 0 && value <= 5,   // a check, with a warning if it fails
  },
  label: { type: String, required: true },
});
</script>

<template>
  <span class="rating" :title="label">
    <i v-for="n in props.stars" :key="n" class="star">★</i>
  </span>
</template>
```

`v-for="n in 3"` counts 1, 2, 3. Pass props like attributes, with `:` for
JavaScript values: `<StarRating label="Pizza" :stars="4" />`. A prop
name in camelCase (`maxStars`) can be written `max-stars` in a template.
Props are read-only in the child: a child never changes them.

A wrong prop doesn't crash: Vue prints a **warning** in the Console
(`Invalid prop: ...`, `Missing required prop: ...`). Read them!

**Testing a component** with Vitest and Vue Test Utils:

```javascript
import { mount } from "@vue/test-utils";
import { describe, expect, test } from "vitest";
import StarRating from "../StarRating.vue";

describe("StarRating", () => {
  test("shows one star per point", () => {
    const wrapper = mount(StarRating, { props: { label: "Pizza", stars: 4 } });
    expect(wrapper.findAll(".star")).toHaveLength(4);
    expect(wrapper.find(".rating").attributes("title")).toBe("Pizza");
  });

  test("updates when the stars change", async () => {
    const wrapper = mount(StarRating, { props: { label: "Pizza" } });
    await wrapper.setProps({ stars: 1 });          // await: Vue redraws first
    expect(wrapper.findAll(".star")).toHaveLength(1);
  });
});
```

`describe`, `test` and `expect(...).toBe(...)` work like unittest's
classes and `assertEqual`. `npm run test:mine` runs every `*.test.js` file
under `src/`; `npm run test:mine -- --watch` re-runs them as you save.

## Your tasks

In `starter/src/components/`:

1. **`BrickBadge.vue`**, props:
   - `color`: a String, required;
   - `studs`: a Number from 1 to 8 (a validator), default 2.

   It shows `<span class="badge">` with `color` as its background (an
   inline style), containing one `<i class="stud"></i>` per stud.
2. **`BrickCard.vue`**, props:
   - `brick`: an Object `{ name, color, studs, count }`, required;
   - `compact`: a Boolean, default false.

   It shows `<article class="card">` with a `BrickBadge` (passing `color`
   and `studs`), `<h3 class="name">` (left out when `compact`), and
   `<p class="count">`: `x3` for three, or `Out of stock` (with the class
   `out` on the card) when `count` is 0.
3. Write `src/components/__tests__/BrickBadge.test.js` with at least three
   tests of your own (one stud count, the default, the colour), and run
   them with `npm run test:mine`.

`App.vue` already shows a small collection: `npm run dev` to see it.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass, your own tests pass, and
`tests/CHECKLIST.md` is ticked. Three of the cases:

| Mounted | Found |
|---------|-------|
| `BrickBadge` with color `#d62828`, studs 4 | four `.stud`s; background `#d62828` |
| `BrickCard` with a brick whose count is 0 | `.count` is `Out of stock` |
| `BrickBadge` with studs 9 | the warning `Invalid prop: custom validator check failed for prop "studs".` |

```bash
npm test
```

```bash
npm run test:mine
```

## Stretch goal

Add a `BrickShelf.vue` that takes an array of bricks and shows a
`BrickCard` for each, plus the total number of bricks. Test it too.

## Reflect

- What's the difference between the course's checks and your own tests?
  Which would you trust more when you change something later?
- Why are props read-only in the child?

## Hints

<details><summary>Hint 1</summary>

`<span class="badge" :style="{ background: color }">` and inside it
`<i v-for="n in studs" :key="n" class="stud"></i>`. In the template you can
use prop names directly.

</details>

<details><summary>Hint 2</summary>

In `BrickCard.vue`, `import BrickBadge from "./BrickBadge.vue";` then
`<BrickBadge :color="brick.color" :studs="brick.studs" />`. If `studs` is
missing from the brick, it's `undefined`, and the badge uses its default.

</details>

<details><summary>Hint 3</summary>

For the colour test: `wrapper.find(".badge").element.style.background`
gives the inline background (the browser may write `#d62828` as
`rgb(214, 40, 40)`).

</details>
