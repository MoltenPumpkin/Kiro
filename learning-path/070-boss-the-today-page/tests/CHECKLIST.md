# Checklist: 070 Boss: The Today Page

- [ ] With `python3 server.py` and `npm run dev` running, the page at
      `http://localhost:5173` shows metrics you created with `curl`, and
      logging on a card changes what `curl .../api/day?...` says.
- [ ] `npm run build` works, and `http://localhost:8070` (no `npm run dev`)
      shows the same page from `dist/`. Refreshing on `/day/...` works.
- [ ] The cards get all their data through props and send everything back
      as `log` events: `MetricCard.vue` doesn't use the store or `fetch`.
- [ ] Only the store calls the API.
- [ ] DevTools' Pinia tab shows the `day` store changing as you log.
- [ ] At least three tests of your own in `src/**/__tests__/` (for example
      for `MetricCard.vue`), passing with `npm run test:mine`.
