# 052 · CSS Paint Shop

**Unit 6: Browser foundations** · Assignment 52 of 100 · Type: **Extend** · Time: about 45 minutes

## Mission

Hammy's party page has been painted, but by someone who typed the same
colour codes over and over. Changing the accent colour means hunting through
the whole file. Bring order to the paint shop: put every colour and size in
one place as **design tokens**, use them everywhere, and then (the reward)
add a **dark theme** by changing just the tokens.

## What you'll learn

- **CSS** rules: selectors, properties and values.
- The **box model**: content, padding, border, margin, and `box-sizing`.
- **Custom properties** (`--name`) and `var()`: design tokens.
- Themes with `[data-theme="dark"]` and `@media (prefers-color-scheme: dark)`.

## Why it matters

Open Kiro's `web/styles.css`: the `:root` block at the top defines tokens
like `--bg`, `--panel`, `--text` and `--accent`, and the rest of the file
only ever says `var(--bg)` and friends. Every metric's colour is a token
too, set from JavaScript. That's why Kiro's whole look can change in one
place.

## The concept

A CSS **rule** picks elements with a **selector** and sets **properties**:

```css
section h2 { color: #8a2be2; margin-bottom: 0.5rem; }
/* "every h2 inside a section": purple text, a small gap below */
```

Common selectors: `p` (every p), `.card` (class="card"), `#rsvp`
(id="rsvp"), `nav a` (an a inside a nav), `[data-theme="dark"]` (an element
with that attribute), `*` (everything).

**The box model.** Every element is a box: its **content**, then **padding**
(space inside the border), the **border**, then **margin** (space outside).
By default `width` only counts the content, which surprises everyone;
`box-sizing: border-box` makes it include padding and border.

**Custom properties** are variables. Define them on `:root` (the `<html>`
element), and every element can use them with `var()`:

```css
:root {
  --sky: #87ceeb;
  --gap: 1rem;
}
.kite { background: var(--sky); padding: var(--gap); }
```

Redefine a variable lower down and everything inside follows. That's how a
theme works:

```css
[data-theme="night"] { --sky: #0b1d3a; }      /* <html data-theme="night"> */
@media (prefers-color-scheme: dark) {        /* the computer is in dark mode */
  :root { --sky: #0b1d3a; }
}
```

## Your tasks

In `starter/styles.css` (the HTML is done):

1. Add `:root` with exactly these tokens: `--bg: #fff8ef`, `--text:
   #2b2118`, `--accent: #d2691e`, `--card: #ffffff`, `--space: 1rem`,
   `--radius: 12px`.
2. Replace every colour in the other rules with the matching `var(--...)`,
   and every `1rem` gap and `12px` corner too, so `raw_colors()` finds none.
3. Add `*, *::before, *::after { box-sizing: border-box; }`.
4. Add a dark theme. `[data-theme="dark"]` sets `--bg: #1d1a17`, `--text:
   #f4ece1` and `--card: #2b2622`. Put the same three inside `@media
   (prefers-color-scheme: dark) { :root { ... } }`.
5. Open the page; then add `data-theme="dark"` to its `<html>` tag and look
   again.

## Done when

All 12 cases in `examples/EXAMPLES.md` pass. Three of them:

| Call | Result |
|------|--------|
| `value('section', 'background')` | `'var(--card)'` |
| `variables('[data-theme="dark"]')` | the three dark tokens |
| `raw_colors()` | `[]` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a `--shadow` token and give sections a soft `box-shadow` that's
lighter in the dark theme.

## Reflect

- How many places would you change to make the accent green now? Before?
- Why does the dark theme only need to change three tokens?

## Hints

<details><summary>Hint 1</summary>

Work down the file: each time you see `#d2691e`, write `var(--accent)`,
and so on. Search for `#` to find what's left.

</details>

<details><summary>Hint 2</summary>

The selector must be written exactly `[data-theme="dark"]`, with double
quotes, for the check to find it.

</details>

<details><summary>Hint 3</summary>

Inside `@media`, the rule is a normal rule: `@media (prefers-color-scheme:
dark) { :root { --bg: #1d1a17; --text: #f4ece1; --card: #2b2622; } }`.

</details>
