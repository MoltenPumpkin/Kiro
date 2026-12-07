# Examples: 079 Remember-Me Locker

Each case mounts `SettingsPanel.vue`, sometimes with values already in localStorage (as if saved on an earlier visit). `storage KEY` reads what localStorage holds for KEY now (`null`: nothing).

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### The defaults

Steps, and what each check found:

```text
mount src/components/SettingsPanel.vue
text .summary   ->   "Theme system, cards, 16px, numbers off."
classes .preview   ->   ["layout-cards", "preview", "theme-system"]
style .preview font-size   ->   "16px"
```

### Choosing dark

Steps, and what each check found:

```text
mount src/components/SettingsPanel.vue
check .theme-dark-choice true
text .summary   ->   "Theme dark, cards, 16px, numbers off."
storage locker.theme   ->   "\"dark\""
```

### Every setting saved

Steps, and what each check found:

```text
mount src/components/SettingsPanel.vue
select #layout cells
fill #font-size 20
check #show-numbers true
storage locker.layout   ->   "\"cells\""
storage locker.fontSize   ->   "20"
storage locker.showNumbers   ->   "true"
```

### Coming back

Mounted with localStorage `locker.theme` = `"dark"`; with localStorage `locker.layout` = `"cells"`; with localStorage `locker.fontSize` = `18`; with localStorage `locker.showNumbers` = `true`.

Steps, and what each check found:

```text
mount src/components/SettingsPanel.vue
text .summary   ->   "Theme dark, cells, 18px, numbers on."
style .preview font-size   ->   "18px"
value #show-numbers   ->   true
value #layout   ->   "cells"
```

### Reset to defaults

Mounted with localStorage `locker.theme` = `"dark"`; with localStorage `locker.fontSize` = `22`.

Steps, and what each check found:

```text
mount src/components/SettingsPanel.vue
click .reset
text .summary   ->   "Theme system, cards, 16px, numbers off."
storage locker.theme   ->   "\"system\""
storage locker.fontSize   ->   "16"
```

## Edge cases

### Nothing saved until something changes

Steps, and what each check found:

```text
mount src/components/SettingsPanel.vue
storage locker.theme   ->   null
storage locker.layout   ->   null
```

### The smallest and largest sizes

Mounted with localStorage `locker.fontSize` = `12`.

Steps, and what each check found:

```text
mount src/components/SettingsPanel.vue
style .preview font-size   ->   "12px"
fill #font-size 24
storage locker.fontSize   ->   "24"
```

## Invalid input

### A theme from the future

Mounted with localStorage `locker.theme` = `"purple"`.

Steps, and what each check found:

```text
mount src/components/SettingsPanel.vue
text .summary   ->   "Theme system, cards, 16px, numbers off."
```

### Not JSON at all

Mounted with localStorage `locker.layout` = `cells`; with localStorage `locker.showNumbers` = `{oops`.

Steps, and what each check found:

```text
mount src/components/SettingsPanel.vue
text .summary   ->   "Theme system, cards, 16px, numbers off."
errors   ->   []
```

### A size out of range

Mounted with localStorage `locker.fontSize` = `99`.

Steps, and what each check found:

```text
mount src/components/SettingsPanel.vue
style .preview font-size   ->   "16px"
```

### The wrong type

Mounted with localStorage `locker.fontSize` = `"16"`; with localStorage `locker.showNumbers` = `1`.

Steps, and what each check found:

```text
mount src/components/SettingsPanel.vue
text .summary   ->   "Theme system, cards, 16px, numbers off."
```
