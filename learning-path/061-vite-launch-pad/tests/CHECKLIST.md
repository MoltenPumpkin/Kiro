# Checklist: 061 Vite Launch Pad

- [ ] `npm install` ran, and `node_modules/` is NOT something you'd commit
      or send to anyone.
- [ ] `npm run dev` shows the page, and saving a change in `App.vue` updated
      the open page without reloading it.
- [ ] `.count` has a huge font, set in a `<style scoped>` section of
      `RocketCountdown.vue` (in the browser's Elements panel the countdown's
      elements carry a `data-v-...` attribute: that's how scoped works).
- [ ] `npm run build` made `dist/`, and `npm run preview` serves it.
