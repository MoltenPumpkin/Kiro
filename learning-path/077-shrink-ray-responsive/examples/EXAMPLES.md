# Examples: 077 Shrink Ray Responsive

Most cases read your CSS: `css FILE SELECTOR PROPERTY MEDIA` finds the value given to PROPERTY for exactly SELECTOR inside exactly that `@media` (no MEDIA: outside any media query), the last one if there are several, or `null` if there's none. One case mounts `App.vue`.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### One column on phones

Steps, and what each check found:

```text
mount src/App.vue
css src/styles.css .layout grid-template-columns (max-width: 640px)   ->   "1fr"
css src/styles.css .cards grid-template-columns (max-width: 640px)   ->   "1fr"
```

### A bar along the bottom

Steps, and what each check found:

```text
mount src/App.vue
css src/styles.css .sidebar position (max-width: 640px)   ->   "fixed"
css src/styles.css .sidebar bottom (max-width: 640px)   ->   "0"
css src/styles.css .sidebar left (max-width: 640px)   ->   "0"
css src/styles.css .sidebar right (max-width: 640px)   ->   "0"
```

### Icons in a row

Steps, and what each check found:

```text
mount src/App.vue
css src/styles.css .sidebar flex-direction (max-width: 640px)   ->   "row"
css src/styles.css .sidebar justify-content (max-width: 640px)   ->   "space-around"
css src/styles.css .nav-link .label display (max-width: 640px)   ->   "none"
```

### Room for the bar

Steps, and what each check found:

```text
mount src/App.vue
css src/styles.css main padding-bottom (max-width: 640px)   ->   "4rem"
```

### Links keep their names

Steps, and what each check found:

```text
mount src/App.vue
count .nav-link   ->   4
attr .nav-link aria-label   ->   "Today"
attr .nav-link:last-child aria-label   ->   "Settings"
attr .sidebar aria-label   ->   "Pages"
```

## Edge cases

### Big enough to tap

Steps, and what each check found:

```text
mount src/App.vue
css src/styles.css .nav-link min-height   ->   "44px"
```

### Desktop is unchanged

Steps, and what each check found:

```text
mount src/App.vue
css src/styles.css .layout grid-template-columns   ->   "12rem 1fr"
css src/styles.css .cards grid-template-columns   ->   "repeat(3, 1fr)"
css src/styles.css .sidebar position   ->   null
css src/styles.css .sidebar flex-direction   ->   "column"
```

### Tablets are unchanged

Steps, and what each check found:

```text
mount src/App.vue
css src/styles.css .cards grid-template-columns (max-width: 900px)   ->   "repeat(2, 1fr)"
css src/styles.css .layout grid-template-columns (max-width: 900px)   ->   "4rem 1fr"
css src/styles.css .sidebar position (max-width: 900px)   ->   null
```

### Icons stay quiet

Steps, and what each check found:

```text
mount src/App.vue
attr .icon aria-hidden   ->   "true"
css src/styles.css .nav-link .label display (max-width: 900px)   ->   "none"
count .card   ->   6
```

## Invalid input

### No other phone sizes

Steps, and what each check found:

```text
mount src/App.vue
css src/styles.css .sidebar position (max-width: 600px)   ->   null
css src/styles.css .sidebar position (min-width: 640px)   ->   null
```

### Selectors are exact

Steps, and what each check found:

```text
mount src/App.vue
css src/styles.css nav position (max-width: 640px)   ->   null
css src/styles.css .label display (max-width: 640px)   ->   null
```

### Properties that aren't set

Steps, and what each check found:

```text
mount src/App.vue
css src/styles.css .card position (max-width: 640px)   ->   null
css src/styles.css .sidebar top (max-width: 640px)   ->   null
```
