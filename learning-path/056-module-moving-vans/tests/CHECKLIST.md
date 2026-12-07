# Checklist: 056 Module Moving Vans

- [ ] `data.js`, `dates.js`, `eggs.js` and `report.js` exist, each holding
      exactly what the handout's table says.
- [ ] `app.js` holds only its imports, `main` and the line calling it.
- [ ] Every module imports only what it uses, with `./` and `.js` in the
      path.
- [ ] `eggs.js` and `dates.js` import nothing from `report.js` or `app.js`;
      no two modules import each other.
- [ ] Nothing is exported that no other file uses (except what you'd want
      to test).
- [ ] The checks passed after each move.
