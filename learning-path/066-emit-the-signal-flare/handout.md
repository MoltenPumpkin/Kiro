# 066 · Emit the Signal Flare

**Unit 7: Vue 3 with the full toolchain** · Assignment 66 of 100 · Type: **Extend** · Time: about 60 minutes

## Mission

The mountain rescue base has three scouts out on the hills. When a scout
fires a flare, the base logs it and raises the alarm. But false alarms
happen, and there's no way to call a flare off. Add a **Cancel flare**
button, send the signal back up to the base, and fix the broken sector
picker so the base can steer the search.

## What you'll learn

- Sending events from a child to its parent with `defineEmits` and `emit`.
- Listening to a child's events with `@event-name`.
- `v-model` on your own components, with `defineModel`.
- "Props down, events up": who owns which data.

## Why it matters

A child must never change its parent's data directly (props are
read-only). It **emits** an event and lets the parent decide. That's how
Kiro's popups say "I'm done": `ModalWindow` emits `close`, and the page that
opened it hides it.

> **How Kiro does it.** `web/js/components/Modal.js` has `emits: ["close"]`
> and calls `this.$emit("close")`. In `<script setup>` that's
> `const emit = defineEmits(["close"])` and `emit("close")`.

## The concept

```vue
<!-- BellButton.vue -->
<script setup>
const props = defineProps({ room: { type: String, required: true } });
const emit = defineEmits(["ring"]);           // the events this component sends
</script>
<template>
  <button @click="emit('ring', props.room)">Ring {{ room }}</button>
</template>
```

```vue
<!-- the parent -->
<BellButton room="Kitchen" @ring="(room) => calls.push(room)" />
```

Anything after the event name in `emit` arrives as the listener's
arguments.

`v-model` on a component is shorthand for a prop called `modelValue` plus
an event called `update:modelValue`. `defineModel()` gives you both as one
ref you can read and write:

```vue
<!-- VolumeKnob.vue, used as <VolumeKnob v-model="volume" /> -->
<script setup>
const volume = defineModel({ type: Number, default: 5 });
function louder() {
  if (volume.value < 10) volume.value += 1;    // emits update:modelValue for you
}
</script>
<template>
  <button @click="louder">{{ volume }} +</button>
</template>
```

## Your tasks

In `starter/src/components/`:

1. **`ScoutCard.vue`:** while its flare is up (the `active` prop), show a
   `<button class="cancel">Cancel flare</button>` that emits `cancel` with
   the scout's name. Add `cancel` to `defineEmits`.
2. **`RescueBase.vue`:** listen for `cancel`: take the scout's flare down
   and log `NAME cancelled the flare`. When the **last** flare comes down,
   the base itself emits `all-clear` (declare it).
3. **`SectorPicker.vue`:** make it work with `v-model` using
   `defineModel` (a Number, default 1). The `.prev` and `.next` buttons
   change it by one, staying within 1 to 9.

`npm install` then `npm run dev` to try it.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Found |
|-------|-------|
| Ana fires, then cancels | `.alert` is `No flares up`; the base emitted `all-clear` |
| a `ScoutCard` for Ana, active; click `.cancel` | it emitted `cancel` with `"Ana"` |
| `.next` twice on the base's picker | `.sector-now` is `Searching sector 3` |

```bash
npm test
```

## Stretch goal

Give each flare a colour: red for "injured", green for "found something".
`ScoutCard` gets two fire buttons and emits the colour with the flare;
the log says which.

## Reflect

- Why doesn't `ScoutCard` remove itself from the list of active flares?
- What's the difference between `defineModel` and a prop plus an event?

## Hints

<details><summary>Hint 1</summary>

`<button v-if="active" class="cancel" @click="emit('cancel', scout.name)">Cancel flare</button>`

</details>

<details><summary>Hint 2</summary>

In `RescueBase.vue`: `const emit = defineEmits(["all-clear"]);` and in your
cancel listener, after removing the name from `up.value`, `if
(up.value.length === 0) emit("all-clear");`.

</details>

<details><summary>Hint 3</summary>

In `SectorPicker.vue`, replace `defineProps` with
`const sector = defineModel({ type: Number, default: 1 });`, use `sector` in
the template, and in `step(by)` set `sector.value` only if the new number is
between 1 and 9.

</details>
