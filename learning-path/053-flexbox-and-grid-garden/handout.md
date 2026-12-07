# 053 · Flexbox and Grid Garden

**Unit 6: Browser foundations** · Assignment 53 of 100 · Type: **Build** · Time: about 50 minutes

## Mission

The community garden has six plots, each with a card: what's growing and
whose it is. Right now the cards are stacked in one long column, and the
header is a jumble. Lay out the garden: the header in a neat row, the cards
in a **grid** that fits as many columns as the screen allows, and each card
tidy inside, with its label at the bottom.

## What you'll learn

- **Flexbox**: laying things out in a row or a column (`display: flex`,
  `justify-content`, `align-items`, `gap`, `flex-wrap`).
- **CSS grid**: laying things out in rows *and* columns
  (`grid-template-columns`, `repeat`, `minmax`, `auto-fill`).
- **Responsive design** with a `@media (max-width: ...)` rule.

## Why it matters

Kiro's Today page is a grid of metric cards that reflows from one column on
a phone to several on a wide screen, and every card lines up its icon, name
and value with flexbox. Search `web/styles.css` for `display: grid` and
`display: flex`: they're everywhere.

## The concept

**Flexbox** lays a box's children out along one line:

```css
.toolbar {
  display: flex;
  justify-content: space-between;   /* spread along the line */
  align-items: center;              /* line up across it */
  gap: 0.5rem;                      /* space between children */
  flex-wrap: wrap;                  /* start a new line when full */
}
.stack { display: flex; flex-direction: column; }   /* top to bottom */
```

Inside a flex column, `margin-top: auto` on a child pushes it to the
bottom, and `align-self: flex-start` stops it stretching across.

**Grid** lays children out in rows and columns:

```css
.gallery {
  display: grid;
  grid-template-columns: repeat(3, 1fr);   /* 3 equal columns */
  gap: 1rem;
}
```

`1fr` is "one share of the free space". The magic line for responsive
cards is `repeat(auto-fill, minmax(200px, 1fr))`: "as many columns as fit,
each at least 200px wide, sharing what's left". No media query needed.

When something must change on small screens, use a **media query**:

```css
@media (max-width: 500px) {
  .toolbar { flex-direction: column; }
}
```

## Your tasks

The HTML and the colours are done. Add these rules to `starter/styles.css`,
exactly as written:

| Selector | Declarations |
|----------|--------------|
| `header` | `display: flex; justify-content: space-between; align-items: center; gap: 1rem;` |
| `nav` | `display: flex; gap: 0.5rem; flex-wrap: wrap;` |
| `.garden` | `display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 1rem;` |
| `.card` | `display: flex; flex-direction: column; gap: 0.5rem;` |
| `.card .tag` | `margin-top: auto; align-self: flex-start;` |

And `@media (max-width: 500px) { header { flex-direction: column;
align-items: flex-start; } }`.

Then open `index.html` and drag the browser window narrower and wider. Tick
off `tests/CHECKLIST.md`.

## Done when

All 12 cases in `examples/EXAMPLES.md` pass and the checklist is ticked.
Three of them:

| Call | Result |
|------|--------|
| `value('.garden', 'display')` | `'grid'` |
| `value('.card', 'flex-direction')` | `'column'` |
| `value('header', 'flex-direction', media='(max-width: 500px)')` | `'column'` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Make the first card (`.card.featured`) span two columns with `grid-column:
span 2`. What happens on a narrow screen?

## Reflect

- When would you pick flexbox, and when grid?
- Why does `auto-fill` with `minmax` need no media query?

## Hints

<details><summary>Hint 1</summary>

Add one rule at a time and refresh the page after each, so you see what each
line does.

</details>

<details><summary>Hint 2</summary>

`.card .tag` (with a space) means "an element with class tag, inside an
element with class card".

</details>

<details><summary>Hint 3</summary>

The `@media` block goes at the end of the file, so it wins over the
`header` rule above it.

</details>
