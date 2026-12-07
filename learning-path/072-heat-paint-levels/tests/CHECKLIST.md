# Checklist: 072 Heat Paint Levels

- [ ] `.l1` to `.l4` are painted with `rgb(var(--rgb) / ...)` at 25%, 50%,
      75% and 100%, and `.l0` stays the neutral colour.
- [ ] The legend's swatches use the same classes and CSS as the squares
      (no colours written twice).
- [ ] With `npm run dev`, changing `color` in `App.vue` repaints everything,
      legend included.
- [ ] No colour other than `--rgb` and the neutral one is written in the
      level rules.
