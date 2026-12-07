# 077 · Shrink Ray Responsive

**Unit 8: Visualization and user experience** · Assignment 77 of 100 · Type: **Extend** · Time: about 65 minutes

## Mission

Zap! The dashboard has been hit by a shrink ray and now has to fit on a
phone. On a big screen it has a sidebar on the left and three columns of
cards; on a tablet, two columns. On a phone, the sidebar should become a
**bar along the bottom** (icons only, easy to tap with a thumb), and the
cards should stack in one column. Same HTML, different layout: that's
**responsive design**.

## What you'll learn

- **Media queries**: `@media (max-width: 640px) { ... }` rules that only
  apply on narrow screens.
- Changing a layout with CSS only: grid columns, `position: fixed`,
  `display: none`.
- Tap targets (at least 44 by 44 pixels) and keeping hidden labels for
  screen readers.
- Testing layouts in the browser's device mode.

## Why it matters

People log their habits on their phone, mostly. Kiro's sidebar turns into a
bottom bar on narrow screens, its cards stack, and its year heatmap
scrolls sideways (starting at the latest week). Without that, Kiro would be
a desktop-only app.

> **How Kiro does it.** Look for `@media (max-width: ...)` near the end of
> `web/styles.css`: the `.sidebar` becomes a fixed bottom bar, the menu
> labels are hidden, and `main` gets room at the bottom so the bar doesn't
> cover the content.

## The concept

A **media query** wraps rules that only apply when a condition is true:

```css
.gallery { display: grid; grid-template-columns: repeat(4, 1fr); }

@media (max-width: 900px) {            /* 900px wide or less */
  .gallery { grid-template-columns: repeat(2, 1fr); }
}

@media (max-width: 500px) {
  .gallery { grid-template-columns: 1fr; }
  .caption { display: none; }
}
```

Later rules win when they match, so put the narrowest query last. The
`<meta name="viewport" content="width=device-width, initial-scale=1">` in
`index.html` is what makes phones report their real width; without it they
pretend to be a desktop and shrink everything.

**A bottom bar** is `position: fixed` along the bottom edge:

```css
.toolbar { position: fixed; left: 0; right: 0; bottom: 0; }
main { padding-bottom: 4rem; }         /* room, so the bar doesn't cover the end */
```

**Hiding a label** with `display: none` also hides it from screen readers,
so an icon-only link needs an `aria-label` to keep its name.

**Tap targets.** A finger is much bigger than a mouse pointer: make
anything tappable at least 44px tall (`min-height: 44px`).

**Try it.** In the browser's developer tools, toggle the device toolbar
(Ctrl+Shift+M, Cmd+Shift+M on a Mac) and drag the width, or pick a phone.

## Your tasks

The dashboard (`src/App.vue`) and its styles (`src/styles.css`) work on big
screens and tablets. Extend them:

1. Give each `.nav-link` in `App.vue` an `aria-label` with its label text
   (`Today`, `Insights`, `Entries`, `Settings`).
2. Give `.nav-link` a `min-height: 44px` (for every screen size).
3. At the end of `src/styles.css`, add `@media (max-width: 640px)` with:
   - `.layout`: `grid-template-columns: 1fr`;
   - `.sidebar`: `position: fixed`, `left: 0`, `right: 0`, `bottom: 0`, and
     `flex-direction: row` with `justify-content: space-around`;
   - `.nav-link .label`: `display: none`;
   - `.cards`: `grid-template-columns: 1fr`;
   - `main`: `padding-bottom: 4rem`.
4. Check it in device mode at 375px wide, and tick off `tests/CHECKLIST.md`.

## Done when

All 12 cases in `examples/EXAMPLES.md` pass and the checklist is ticked.
Three of them:

| Looked up | Found |
|-----------|-------|
| `.sidebar` `position` in `(max-width: 640px)` | `fixed` |
| `.cards` `grid-template-columns` in `(max-width: 900px)` | `repeat(2, 1fr)` (unchanged) |
| the first `.nav-link`'s `aria-label` | `Today` |

```bash
npm test
```

## Stretch goal

Show the bottom bar's active page with a small bar above its icon, and
respect `env(safe-area-inset-bottom)` so phones with a home indicator don't
cover it.

## Reflect

- Why put the phone query after the tablet one?
- What else would you change for phones that CSS alone can't do?

## Hints

<details><summary>Hint 1</summary>

The checks read the value each property is given inside exactly
`@media (max-width: 640px)`, for exactly the selectors listed, so write
them that way.

</details>

<details><summary>Hint 2</summary>

`<a v-for="link in links" :key="link.label" class="nav-link" href="#" :aria-label="link.label">`

</details>

<details><summary>Hint 3</summary>

The sidebar is already `display: flex` with `flex-direction: column`; in
the phone query only the direction (and the position) needs to change.

</details>
