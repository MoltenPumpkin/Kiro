# 061 · Vite Launch Pad

**Unit 7: Vue 3 with the full toolchain** · Assignment 61 of 100 · Type: **Build** · Time: about 60 minutes

## Mission

Mission control needs a countdown! You'll set up your first real Vue
project (the way most Vue apps in the world are built) with **npm** and
**Vite**, then write your first **single-file component**: a big rocket
countdown with Launch and Abort buttons. Keep the page open while you edit
and watch it change the instant you save.

## What you'll learn

- **npm**: `package.json`, `npm install`, and running scripts with `npm run`.
- **Vite**: a dev server with hot reload, and `npm run build` for a
  production bundle.
- A **single-file component** (`.vue`): `<template>`, `<script setup>` and
  `<style scoped>` in one file.
- Using one component inside another.

## Why it matters

Every Vue page in unit 7 (and the rebuilt Kiro at the end of the course) is
an npm project like this one. Vite turns your `.vue` files into plain
JavaScript the browser understands, reloads the page as you type, and
packs everything into a few small files for production.

> **How Kiro does it.** Kiro skips the toolchain: `web/index.html` loads one
> ready-made file, `web/vendor/vue.esm-browser.prod.js`, and each component
> in `web/js/components/` is a JavaScript object with its HTML in a
> `template:` string. That's simple, but there's no hot reload, no
> scoped styles, no tests and no build. A `.vue` file is the same component
> with each part in its own section.

## The concept

**npm** (Node's package manager) installs other people's code. Your
project's `package.json` lists what it needs, with exact versions, and
some **scripts**:

```json
{
  "scripts": { "dev": "vite", "build": "vite build", "test": "..." },
  "dependencies": { "vue": "3.5.47" },
  "devDependencies": { "vite": "8.4.1", "@vitejs/plugin-vue": "6.1.1" }
}
```

`npm install` downloads them into `node_modules/` (big, never committed:
anyone can recreate it). `npm run dev` runs the `dev` script.
`dependencies` are needed by the page itself; `devDependencies` only while
building and testing.

A **single-file component** keeps one piece of the page together:

```vue
<script setup>
import { useClock } from "../composables/useClock.js";
const { time, reset } = useClock();      // names here are usable below
</script>

<template>
  <p class="clock">{{ time }}</p>        <!-- {{ }} shows a value -->
  <button @click="reset">Reset</button>  <!-- @click calls a function -->
</template>

<style scoped>
.clock { font-size: 3rem; }              /* scoped: only this component */
</style>
```

To use it, import it and write its name as a tag:

```vue
<script setup>
import ClockFace from "./components/ClockFace.vue";
</script>
<template>
  <ClockFace />
</template>
```

A colon before an attribute means "this is JavaScript": `:disabled="busy"`
disables the button while `busy` is true. Unit 7 explains all of this
properly in the next assignments; today, just get it on the screen.

## Your tasks

Do this in `starter/`. You need Node.js 20.19 or newer (`node --version`).

1. Run `npm install`, then `npm run dev`, and open the address it prints
   (`http://localhost:5173`). You'll see "Mission control".
2. Create `src/components/RocketCountdown.vue`. Its `<script setup>` gets
   `label`, `status`, `running`, `launch` and `abort` from
   `useCountdown(10)` (in `src/composables/useCountdown.js`, already
   written). Its template shows:
   - `<p class="count">` with `label`;
   - `<p class="status">` with `status`;
   - `<button class="launch">Launch</button>`, calling `launch`, disabled
     while `running`;
   - `<button class="abort">Abort</button>`, calling `abort`.
3. Give `.count` a huge font in a `<style scoped>` section.
4. Use `<RocketCountdown />` in `src/App.vue`, under the mission line.
5. With `npm run dev` still running, change the mission name in `App.vue`
   and save: the page updates without a reload.
6. Run `npm run build`, then `npm run preview`, and open the production
   version. Look in `dist/` at what Vite made.

## Done when

All 10 cases in `examples/EXAMPLES.md` pass and `tests/CHECKLIST.md` is
ticked. Three of them:

| Steps | Found |
|-------|-------|
| open the app | `.count` is `T-10`, `.status` is `Ready` |
| Launch, wait 3 seconds | `.count` is `T-7` |
| Launch, wait 10 seconds | `.count` is `Liftoff!` |

From `starter/` (after `npm install`):

```bash
npm test
```

## Stretch goal

Add a third button, **Hold**, that pauses the countdown and lets Launch
carry on from where it stopped. You'll need to add a `hold` function to
`useCountdown.js` too.

## Reflect

- What would you need to send a friend so they can run your project? What
  would you leave out?
- `npm run build` made a few files with odd names like `index-B2x7.js`.
  Why might the name change each time the code changes?

## Hints

<details><summary>Hint 1</summary>

The top of `RocketCountdown.vue`:

```vue
<script setup>
import { useCountdown } from "../composables/useCountdown.js";
const { label, status, running, launch, abort } = useCountdown(10);
</script>
```

</details>

<details><summary>Hint 2</summary>

`<button class="launch" :disabled="running" @click="launch">Launch</button>`

</details>

<details><summary>Hint 3</summary>

In `App.vue`: `import RocketCountdown from "./components/RocketCountdown.vue";`
in the script, and `<RocketCountdown />` in the template. A blank page? Look
at the terminal running `npm run dev` and the browser's Console: Vite
reports mistakes in both.

</details>
