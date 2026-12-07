# Checklist: 100 Boss: mini-Kiro Launch Day

The audit catches what a program can see. These need a person:

- [ ] **Keyboard only.** With the mouse out of reach: log a glass on
      Today, add and rename a metric, open a day on Insights, filter and
      delete an entry. Every control is reachable with Tab, works with
      Enter or Space, and shows where focus is.
- [ ] **Dialogs.** The delete dialogs close with Escape, and focus goes
      somewhere sensible afterwards.
- [ ] **Screen reader** (VoiceOver: Cmd+F5 on a Mac; NVDA on Windows;
      Orca on Linux): the Entries table reads its caption and column
      headers, and every Delete button says what it deletes.
- [ ] **Zoom to 200%**: nothing is cut off or overlaps.
- [ ] **Phone width** (DevTools' device toolbar, 360 px): every page works
      without sideways scrolling.
- [ ] **The CSV** opens in a spreadsheet with one row per entry and the
      right values.
- [ ] **A full backup round trip**: `python3 backup.py make`, delete an
      entry in the app, `python3 backup.py restore backups/...`, reload: it's back.
- [ ] Your `ci.yml` from 95 runs all of this on every push (if you use
      GitHub, the Actions tab is green).
- [ ] `PERF.md` from 98 is still true (`python3 bench.py`).
- [ ] You wrote a short `README.md` for mini-Kiro: what it is, how to run
      it, how to test it, how to back it up.
