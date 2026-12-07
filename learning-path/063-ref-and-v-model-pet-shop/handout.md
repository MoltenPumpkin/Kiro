# 063 · Ref and v-model Pet Shop

**Unit 7: Vue 3 with the full toolchain** · Assignment 63 of 100 · Type: **Build** · Time: about 60 minutes

## Mission

The pet shelter wants an adoption form with a **live preview**: as you type
the pet's name, pick its species and set its age, a little card shows what
the adoption certificate will say. Press Adopt and the pet joins the list
of happy adoptions. No `querySelector`, no `textContent`: Vue keeps the page
in step with your data.

## What you'll learn

- The **Composition API** in `<script setup>`.
- Reactive data: `ref` (one value) and `reactive` (an object).
- Events with `@click`, `@submit.prevent`.
- Two-way binding with `v-model` (and `v-model.number`, `.trim`).

## Why it matters

Compare this with assignment 57, where every click had to call `draw()` to
update the page by hand. Here you change the data and Vue redraws whatever
uses it. Every form in Kiro (adding a metric, editing a day, typing a
value) works this way.

> **How Kiro does it.** Kiro's components use the older **Options API**:
> `data() { return { name: "" } }` instead of `ref("")`, and methods in a
> `methods: {}` object (see `web/js/components/MetricEditor.js`). The
> template, `v-model` and `@click` are the same. New Vue code uses the
> Composition API, which keeps each feature's data and functions together.

## The concept

```vue
<script setup>
import { reactive, ref } from "vue";

const count = ref(0);                     // one value: read/write count.value
const form = reactive({ title: "", stars: 3 });   // an object: form.title
const saved = ref([]);

function save() {
  saved.value.push(`${form.title} (${form.stars})`);
  form.title = "";                        // the input empties itself
  count.value += 1;
}
</script>

<template>
  <form @submit.prevent="save">           <!-- .prevent: don't reload the page -->
    <input v-model.trim="form.title">     <!-- typing changes form.title, and back -->
    <input v-model.number="form.stars" type="number">
    <button :disabled="form.title === ''">Save</button>
  </form>
  <p>{{ count }} saved</p>                <!-- no .value needed in the template -->
  <li v-for="item in saved" :key="item">{{ item }}</li>
</template>
```

- `ref(x)` wraps a value. In the script you use `.value`; in the template
  Vue unwraps it for you.
- `reactive({...})` makes an object whose properties are all watched. Don't
  replace the whole object (`form = {...}`): change its properties.
- `v-model` on an `<input>`, `<select>` or checkbox keeps the element and
  the data equal both ways. `.number` turns the text into a number (an
  empty box stays `""`), `.trim` removes spaces at the ends.
- `@click="save"` and `@submit.prevent="save"` call your function.

## Your tasks

Build `starter/src/components/PetForm.vue` (the page and an empty component
are there):

1. Keep the form in one `reactive` object: `name` (`""`), `species`
   (`"dog"`), `age` (`""`) and `vaccinated` (`false`), and bind
   `#name`, `#species` (a select: dog, cat, rabbit), `#age` (a number box)
   and `#vaccinated` (a checkbox) with `v-model`. Trim the name.
2. The preview card `.preview` shows, live:
   - `.preview-name`: the name, or `Your pet` while it's empty;
   - `.preview-species`: the species;
   - `.preview-age`: `1 year old`, `N years old`, or `Age unknown` while
     the age box is empty;
   - `.badge` with `Vaccinated`, only when ticked.
3. If the age is below 0, show `<p class="error">Age can't be negative.</p>`.
4. `#adopt` (the form's button) is disabled while the name is empty or the
   age is negative. Submitting adds `NAME the SPECIES` to a list `ul.adopted`
   (newest last), empties the form back to its start, and updates
   `.total`: `No pets adopted yet.`, `1 pet adopted` or `N pets adopted`.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Found |
|-------|-------|
| type `Rex` | `.preview-name` is `Rex` |
| type `Rex`, age `1`, Adopt | `.adopted li` is `Rex the dog`; the name box is empty again |
| age `-2` | `.error` shows; `#adopt` is disabled |

```bash
npm test
```

## Stretch goal

Add a "Remove" button to each adopted pet. Then make the list survive a
page reload with `localStorage` (assignment 57).

## Reflect

- In 57 you wrote `draw()`. Where did that work go?
- Why does `ref` need `.value` in the script but not in the template?

## Hints

<details><summary>Hint 1</summary>

```javascript
const START = { name: "", species: "dog", age: "", vaccinated: false };
const pet = reactive({ ...START });
const adopted = ref([]);
```

To empty the form: `Object.assign(pet, START);`.

</details>

<details><summary>Hint 2</summary>

Small functions keep the template tidy, for example
`function ageText() { if (pet.age === "") return "Age unknown"; ... }`. Call
it in the template: `{{ ageText() }}`.

</details>

<details><summary>Hint 3</summary>

`function canAdopt() { return pet.name !== "" && !(pet.age < 0); }`. Then
`<button id="adopt" :disabled="!canAdopt()">Adopt</button>` inside
`<form @submit.prevent="adopt">`. (`"" < 0` is false, so an empty age is
fine.)

</details>
