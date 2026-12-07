# Checklist: 076 Keyboard-Only Quest

- [ ] Every light is a `<button class="light">` with an `aria-label`
      (`Light ROW, COLUMN`) and `aria-pressed` that follows its state.
- [ ] New game is a `<button class="again">`.
- [ ] Arrow keys move focus between lights and stop at the edges of the
      board; Tab moves from the board to New game.
- [ ] `.moves` has `aria-live="polite"`; the win message has
      `role="status"`; winning moves focus to New game.
- [ ] Lights have a clear `:focus-visible` outline.
- [ ] You played a whole game with the keyboard only (Tab, arrows, Space or
      Enter), with the mouse out of reach.
- [ ] The checks still pass, and the game plays exactly as before.
