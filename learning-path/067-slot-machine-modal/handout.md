# 067 · Slot Machine Modal

**Unit 7: Vue 3 with the full toolchain** · Assignment 67 of 100 · Type: **Refactor** · Time: about 60 minutes

## Mission

The arcade's slot machine pops up three different windows: the rules, a
win and the jackpot. Someone copy-pasted the popup three times: the dark
backdrop, the header, the × button and the Escape key, all written out
again in each. Collapse them into one reusable `ModalWindow.vue` with
**slots**, and send it to the end of the page with **Teleport**, without
changing what players see.

## What you'll learn

- **Slots**: letting the parent fill parts of a component with its own
  content (a default slot and named slots).
- `<Teleport>`: rendering part of a component somewhere else in the page.
- Listening to the keyboard on the whole page, and cleaning up with
  `onMounted` / `onUnmounted`.

## Why it matters

Kiro has exactly one popup component, used by the day editor, the metric
editor and the confirm dialogs. Fix a popup bug once and it's fixed
everywhere. Without slots, every popup would be its own copy.

> **How Kiro does it.** Read `web/js/components/Modal.js`: a `title` prop,
> a default `<slot />` for the body, a `footer` slot for the buttons, and
> it emits `close` on the × button, the Escape key or a click on the dimmed
> background. You're writing the `.vue` version of it.

## The concept

A **slot** is a hole in a component's template that the parent fills:

```vue
<!-- InfoPanel.vue -->
<template>
  <section class="panel">
    <h2><slot name="heading">Info</slot></h2>   <!-- a named slot, with a default -->
    <slot />                                   <!-- the default slot -->
    <footer v-if="$slots.actions"><slot name="actions" /></footer>
  </section>
</template>
```

```vue
<!-- using it -->
<InfoPanel>
  <template #heading>Opening hours</template>
  <p>Every day, 9 to 5.</p>                     <!-- goes into the default slot -->
  <template #actions><button>Book</button></template>
</InfoPanel>
```

The parent's content can use the parent's own data and functions.
`$slots.actions` is only there if the parent filled that slot.

**Teleport** moves part of the template to another place in the page, here
the end of `<body>`, so a popup is never clipped or hidden by its parent's
CSS:

```vue
<Teleport to="body">
  <div class="overlay">...</div>
</Teleport>
```

It still belongs to the component: it uses its data and disappears with it.

**Page-wide keys.** A popup listens on the whole `document`, and must stop
listening when it closes, or the listeners pile up:

```javascript
import { onMounted, onUnmounted } from "vue";
function onKey(event) {
  if (event.key === "Escape") emit("close");
}
onMounted(() => document.addEventListener("keydown", onKey));
onUnmounted(() => document.removeEventListener("keydown", onKey));
```

## Your tasks

This is a **Refactor**: the checks already pass. Keep them passing.

1. Create `src/components/ModalWindow.vue`. It has:
   - a `title` prop and the event `close`;
   - the same HTML and classes the popups use now: `.modal_backdrop`, a
     `.modal` section with `role="dialog"` and `aria-label` set to the title,
     `.modal_header` with the `h2` and the `.close` button, `.modal_body` for
     the default slot, and `.modal_footer` for a `footer` slot, left out
     when it's empty;
   - `<Teleport to="body">` around all of it;
   - `close` emitted on ×, Escape, and a click on the backdrop itself.
2. Rewrite the three popups in `SlotMachine.vue` with `ModalWindow`, and
   remove the old popup code (including its Escape handling) and its CSS.
3. Tick off `tests/CHECKLIST.md`.

## Done when

The 11 cases in `examples/EXAMPLES.md` still pass, and the checklist is
ticked. Three of them:

| Steps | Found |
|-------|-------|
| click Rules | `.modal h2` is `How to play` |
| spin `seven seven seven` | `.modal h2` is `JACKPOT!`, `.coins` is `59 coins` |
| win, then press Escape | no `.modal` |

```bash
npm test
```

## Stretch goal

Add a `wide` prop that makes the window wider, as Kiro's has, and use it
for the rules.

## Reflect

- `SlotMachine.vue` got shorter. What else got better?
- Why would a popup inside a box with `overflow: hidden` need Teleport?

## Hints

<details><summary>Hint 1</summary>

Copy one popup's HTML into `ModalWindow.vue`. Replace its title text with
`{{ title }}`, its body with `<slot />`, and its footer with
`<footer v-if="$slots.footer" class="modal_footer"><slot name="footer" /></footer>`.

</details>

<details><summary>Hint 2</summary>

The backdrop closes only when the click was on the backdrop itself, not on
the window inside it: `@click.self="emit('close')"`.

</details>

<details><summary>Hint 3</summary>

In `SlotMachine.vue`:

```vue
<ModalWindow v-if="open === 'rules'" title="How to play" @close="open = null">
  <p>...</p>
  <template #footer><button @click="open = null">Got it</button></template>
</ModalWindow>
```

</details>
