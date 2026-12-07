# 051 · HTML House Party

**Unit 6: Browser foundations** · Assignment 51 of 100 · Type: **Build** · Time: about 40 minutes

## Mission

Hammy the hamster is turning two, and needs an invitation web page. Build it
in **HTML**, using the right element for every part: a header with a
navigation bar, a main area with three sections, and a footer. Then open it
in your browser.

## What you'll learn

- What **HTML** is: elements, tags and attributes.
- The skeleton of every page: `<!DOCTYPE html>`, `<html>`, `<head>`, `<body>`.
- **Semantic elements**: `header`, `nav`, `main`, `section`, `footer`,
  headings, lists, links, `time`, `address`, `img` with `alt`.
- Why the right element matters for screen readers and search.

## Why it matters

Open Kiro's `web/index.html`: a `<head>` with `charset`, `viewport`, a
`title` and a stylesheet, and a `<body>` where Vue builds the page. Kiro's
components use `<header>`, `<nav>`, `<main>`, `<section>` and `<button>`
rather than plain `<div>`s, so keyboards and screen readers can find their
way around. That all starts here.

## The concept

**HTML** (HyperText Markup Language) describes what's on a page. It's made
of **elements**, written with **tags**:

```html
<p class="note">Bring <strong>snacks</strong>!</p>
```

`<p>` opens a paragraph and `</p>` closes it. `class="note"` is an
**attribute**: extra information about the element. Elements nest inside
each other like boxes. A few, like `<img>` and `<meta>`, are **void**: they
have no content and no closing tag.

Every page has the same skeleton:

```html
<!DOCTYPE html>
<html lang="en">                         <!-- the page's language -->
<head>                                   <!-- information about the page -->
  <meta charset="utf-8">                 <!-- how the text is encoded -->
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Robot Picnic</title>            <!-- shown on the browser tab -->
  <link rel="stylesheet" href="styles.css">
</head>
<body>                                   <!-- what you see -->
  <header><h1>Robot Picnic</h1></header>
  <main>
    <section id="food">
      <h2>Food</h2>
      <ul><li>Bolts</li><li>Oil cake</li></ul>
    </section>
  </main>
  <footer><p>Beep boop.</p></footer>
</body>
</html>
```

**Semantic** elements say what a part *is*: `<header>` (the top of the page),
`<nav>` (the main links), `<main>` (the main content, once per page),
`<section>` (a part with its own heading), `<footer>`. Headings go from
`<h1>` (once) down to `<h6>`, without skipping levels. Screen readers let
people jump between them, so a page built from plain `<div>`s is much harder
to use.

Some more: `<a href="#food">` links to the element with `id="food"` on the
same page; `<a href="mailto:...">` opens an email. `<time
datetime="2026-12-12T15:00">` marks a date a computer can read.
`<address>` holds contact details. `<img src="..." alt="...">` needs `alt`
text, read aloud to people who can't see the picture.

## Your tasks

Rewrite `starter/index.html` so it has, in this order:

1. The skeleton: `lang="en"`, `charset` utf-8, the viewport `meta`, the
   title `Hammy's Birthday Party`, and the stylesheet `styles.css`.
2. A `<header>` with an `<h1>` reading `Hammy's Birthday Party`, the picture
   `hamster.svg` (with `alt` text), and a `<nav>` with three links: `When`
   (`#when`), `Where` (`#where`) and `RSVP` (`#rsvp`).
3. A `<main>` with three `<section>`s, with ids `when`, `where` and `rsvp`,
   each starting with an `<h2>`: `When`, `Where`, `RSVP`.
   - `when`: a sentence with a `<time datetime="2026-12-12T15:00">`.
   - `where`: an `<address>`.
   - `rsvp`: an email link with the text `Send Hammy an email` (to
     `mailto:hammy@example.com`), then an `<h3>` `Please bring` and a `<ul>`
     with three things to bring.
4. A `<footer>` with a short paragraph.

Then open `index.html` in your browser (double-click it).

## Done when

All 13 cases in `examples/EXAMPLES.md` pass. They read your HTML with a
small helper, `tests/probe.py`. Three of them:

| Call | Result |
|------|--------|
| `texts('h2')` | `['When', 'Where', 'RSVP']` |
| `missing_alt()` | `0` |
| `unclosed()` | `[]`: every element you opened, you closed |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a fourth section, `menu`, with a `<table>` of party snacks and their
prices (`<thead>`, `<tbody>`, `<th>`, `<td>`). Add it to the nav too.

## Reflect

- Why is `<nav>` better than `<div class="nav">` if both look the same?
- Who reads your `alt` text?

## Hints

<details><summary>Hint 1</summary>

Start from the skeleton in the concept and change the names. Indent each
element inside its parent so you can see the nesting.

</details>

<details><summary>Hint 2</summary>

The nav is `<nav><a href="#when">When</a> <a href="#where">Where</a> <a
href="#rsvp">RSVP</a></nav>`, inside the `<header>`.

</details>

<details><summary>Hint 3</summary>

If `unclosed()` lists a tag, search for every `<that-tag` and check each has
its `</that-tag>`. Void elements (`img`, `meta`, `link`) never need one.

</details>
