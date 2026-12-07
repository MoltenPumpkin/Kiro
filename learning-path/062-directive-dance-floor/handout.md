# 062 · Directive Dance Floor

**Unit 7: Vue 3 with the full toolchain** · Assignment 62 of 100 · Type: **Extend** · Time: about 55 minutes

## Mission

The dance floor shows a coloured tile for every dancer, with their score.
It works, but it's missing the best part: the **spotlight**. Add a spotlight
on the top dancer, dim the dancers who are resting, and announce the leader,
all with Vue's template syntax.

## What you'll learn

- Showing values with `{{ }}`.
- Lists with `v-for`, and why every item needs a `:key`.
- Showing things or not with `v-if`, `v-else-if` and `v-else`.
- Binding attributes: `:class` and `:style`.

## Why it matters

A template is where most of a Vue component's work happens. Kiro's Today
page uses every one of these: a `v-for` over the metrics, `:style` to give
each card its colour, `:class` to mark a card done, and `v-if` to switch
between Cards and Cells.

> **How Kiro does it.** Look at the `template:` string in
> `web/js/views/TodayView.js`: `v-for="card in cards" :key="card.tracker.id"`,
> `:class="{ done: card.done }"` and `:style="{ '--color': ... }"`. The
> syntax is identical inside a `.vue` file's `<template>`.

## The concept

Inside a template, `{{ }}` and anything starting with `v-` or `:` is
JavaScript, which can use the names from `<script setup>`:

```vue
<script setup>
const props = defineProps({ planets: Array });   // given by the parent (more in 65)
function isGiant(planet) {
  return planet.size > 50000;
}
</script>

<template>
  <ul v-if="planets.length > 0">
    <li v-for="planet in planets" :key="planet.name"
        :class="{ giant: isGiant(planet), ringed: planet.rings }"
        :style="{ color: planet.color }">
      {{ planet.name }}
      <span v-if="isGiant(planet)" class="tag">giant</span>
    </li>
  </ul>
  <p v-else class="empty">No planets.</p>
</template>
```

- `v-for` repeats the element once per item. `:key` gives each copy an
  identity, so when the list changes Vue moves the right element instead
  of re-using the wrong one. Keys must be unique.
- `:class="{ giant: test }"` adds the class `giant` only while `test` is
  true. Plain `class="..."` and `:class` can sit together.
- `:style="{ color: ... }"` sets inline styles from data.
- `v-if` adds or removes the element. `v-else` must come straight after.
- A function used in the template runs again every time the component
  redraws, so it always sees the current data.

## Your tasks

`starter/src/components/DanceFloor.vue` gets a list of dancers (each
`{ name, color, score, energy }`) and already shows a `.tile` per dancer,
or "The floor is empty." Extend it:

1. **Spotlight:** the dancer with the highest score gets the class
   `spotlight` and an extra `<span class="star">★</span>` in their tile. A
   tie goes to the first of them in the list. Nobody gets it while every
   score is 0.
2. **Resting:** dancers whose `energy` is 0 get the class `resting`. Style
   `.resting` with `opacity: 0.4`.
3. **Leader:** below the tiles, a `<p class="leader">` says `Top dancer:
   NAME (SCORE)`, or `Nobody's dancing yet.` when nobody has the spotlight.
   Don't show it at all when the floor is empty.

Run `npm install` and `npm run dev` in `starter/` to see the floor.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Dancers (name: score) | Found |
|-----------------------|-------|
| Ana: 7, Bo: 9, Cy: 4 | `.spotlight .name` is `Bo`; `.leader` is `Top dancer: Bo (9)` |
| Ana: 9, Bo: 9 | only Ana has the spotlight |
| all scores 0 | no `.star`; `.leader` is `Nobody's dancing yet.` |

```bash
npm test
```

## Stretch goal

Show the tiles in score order, highest first, without changing the
`dancers` list itself (`[...dancers].sort(...)` makes a sorted copy).

## Reflect

- What would go wrong with `:key="dancer.score"`?
- Your spotlight function goes through every dancer, for every tile. When
  would that start to matter? (Assignment 64 has the answer.)

## Hints

<details><summary>Hint 1</summary>

Write a function in `<script setup>` that finds the top dancer:

```javascript
function topDancer() {
  let top = null;
  for (const dancer of props.dancers) {
    if (dancer.score > (top?.score ?? 0)) top = dancer;
  }
  return top;
}
```

Strictly greater (`>`) keeps the first of a tie, and starting from 0 means
nobody wins with 0.

</details>

<details><summary>Hint 2</summary>

`:class="{ spotlight: dancer === topDancer(), resting: dancer.energy === 0 }"`

</details>

<details><summary>Hint 3</summary>

The leader needs three cases: no paragraph at all (empty floor), a top
dancer, or nobody. `<template v-if="dancers.length > 0">` wraps elements
without adding one to the page; inside it, use `v-if` / `v-else` on two
`<p class="leader">`s.

</details>
