# 076 · Keyboard-Only Quest

**Unit 8: Visualization and user experience** · Assignment 76 of 100 · Type: **Refactor** · Time: about 75 minutes

## Mission

"Lights Out" is a little puzzle: press a light and it flips, along with its
neighbours above, below, left and right. Turn every light off to win. The
game works... with a mouse. Unplug the mouse and you can't play at all, and
a screen reader just hears "group, group, group". Make it playable by
keyboard and screen reader, **without changing how it plays**.

## What you'll learn

- **Accessibility** (a11y): making a page usable by everyone, including
  people who use a keyboard, a screen reader or a switch.
- Real `<button>`s instead of clickable `<div>`s.
- `aria-label`, `aria-pressed`, `aria-live` and `role`.
- Moving keyboard **focus** on purpose, and arrow-key navigation.

## Why it matters

Kiro's calendar squares are `<button>`s with an `aria-label` like
"5 December: 3 glasses", the Yes/No cards use `aria-pressed`, popups move
focus into themselves, and toasts are announced with `role="status"`.
None of that is visible, but it decides whether the app works at all for
someone who can't use a mouse.

> **How Kiro does it.** In `web/js/components/Heatmap.js` every day is a
> `<button class="hcell" :aria-label="...">`; `Modal.js` focuses its first
> box when it opens; `Toast.js` is `role="status" aria-live="polite"`.

## The concept

**Use the right element.** A `<div @click>` can't be reached with Tab and
can't be pressed with Enter or Space. A `<button>` can, for free, and a
screen reader announces it as a button. Rule one of accessibility: use the
native element before reaching for ARIA.

**Name things.** A button with no text (just a colour) needs a name:

```vue
<button class="swatch" :aria-label="`Colour ${index + 1}`"></button>
```

**Say the state.** A button that's on or off says so with `aria-pressed`:

```vue
<button :aria-pressed="on ? 'true' : 'false'" @click="on = !on">Bold</button>
```

**Announce changes.** Text in an element with `aria-live="polite"` (or
`role="status"`) is read out when it changes, without moving focus.

**Arrow keys in a grid.** Tab through 25 squares is tedious. Common
practice: arrows move between squares, Tab leaves the grid. Keep refs to
the buttons and call `.focus()`:

```javascript
function onKey(event, index) {
  const step = { ArrowRight: 1, ArrowLeft: -1, ArrowDown: width, ArrowUp: -width }[event.key];
  if (step === undefined) return;
  event.preventDefault();                    // don't scroll the page
  buttons.value[index + step]?.focus();
}
```

`const buttons = ref([])` with `ref="buttons"` on an element inside
`v-for` collects them all into an array.

## Your tasks

This is a **Refactor**: the checks already pass, and they must keep
passing. They click the same classes (`.light`, `.again`), so keep those.
In `src/components/LightsGame.vue`:

1. Make every light a `<button class="light">` with an `aria-label` like
   `Light 1, 2` (row, column) and `aria-pressed` saying whether it's on.
2. Make **New game** a real `<button class="again">`.
3. Arrow keys move focus between lights (and stop at the edges).
4. `.moves` is announced when it changes (`aria-live="polite"`), and the
   win message is `role="status"`. When you win, focus moves to New game.
5. Visible focus: a clear `:focus-visible` outline on the lights.
6. Tick off `tests/CHECKLIST.md`, then play a whole game without a mouse.

## Done when

The 11 cases in `examples/EXAMPLES.md` still pass and the checklist is
ticked. Three of them:

| Steps | Found |
|-------|-------|
| press the middle of a 3×3 board with one corner on | 6 lights on, `Moves: 1` |
| press the last light needed | `.won` is `All dark. You win!` |
| press a light after winning | nothing changes |

```bash
npm test
```

## Stretch goal

Add a "Hint" button that announces (in a live region) which light to press
next, for people who can't see the board at all.

## Reflect

- What did you learn by playing with only a keyboard? With a screen reader
  (VoiceOver: Cmd+F5 on a Mac; Narrator: Ctrl+Win+Enter on Windows)?
- Which of your changes would also help people with a mouse?

## Hints

<details><summary>Hint 1</summary>

```vue
<button v-for="(on, c) in row" :key="c" ref="buttons" class="light" :class="{ on }"
        :aria-label="`Light ${r + 1}, ${c + 1}`" :aria-pressed="on ? 'true' : 'false'"
        @click="press(r, c)" @keydown="onKey($event, r * row.length + c)"></button>
```

</details>

<details><summary>Hint 2</summary>

For focus on winning: `const again = ref(null)` with `ref="again"` on the
button, then in `press`, after the move, `if (won.value) nextTick(() =>
again.value?.focus());` (`nextTick` waits until Vue has updated the page).

</details>

<details><summary>Hint 3</summary>

"Stop at the edges": for left and right, check the column stays within
the row (`c + 1 < width`, `c > 0`), not just that the index exists.

</details>
