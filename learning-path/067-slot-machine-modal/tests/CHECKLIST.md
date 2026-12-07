# Checklist: 067 Slot Machine Modal

- [ ] `src/components/ModalWindow.vue` exists, with a `title` prop, a
      declared `close` event, a default slot and a `footer` slot.
- [ ] Its content is inside `<Teleport to="body">` (in the browser's
      Elements panel the popup is now the last thing in `<body>`).
- [ ] The footer is left out when the parent doesn't fill the `footer` slot.
- [ ] It adds its Escape listener when it opens and removes it when it
      closes (`onMounted` / `onUnmounted`); `SlotMachine.vue` has no
      keyboard code left.
- [ ] `SlotMachine.vue` has no popup HTML or popup CSS left: all three
      popups use `<ModalWindow>`.
- [ ] The checks passed after every step.
