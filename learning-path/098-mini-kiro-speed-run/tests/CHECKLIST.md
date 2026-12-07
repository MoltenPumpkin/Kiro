# Checklist: 098 mini-Kiro Speed Run

The checks only prove nothing changed. These prove it got faster:

- [ ] Before changing anything, you ran `python3 bench.py` and
      `python3 bench.py --metrics 1000` and wrote the times and query
      counts in `PERF.md`.
- [ ] `store.day()` runs **one** SQL query, whatever the number of
      metrics (`bench.py` prints `1 SQL queries`).
- [ ] `bench.py` still says `day() gives the same answers as the simple version`.
- [ ] `EXPLAIN QUERY PLAN` for your query shows it searching `entries`
      with an index (`USING INDEX entries_by_date`), not a `SCAN entries`.
- [ ] After: both `bench.py` runs again, written in `PERF.md` next to the
      before numbers, with the speed-up (before ÷ after).
- [ ] `npm run build` lists `MetricsPage-....js` and `InsightsPage-....js`
      as files of their own, and the main `index-....js` got smaller
      (both sizes in `PERF.md`).
- [ ] In the browser's Network tab, opening `/` doesn't load the Insights
      page's file; clicking **Insights** does.
- [ ] Your own suites (`python3 -m unittest discover -s tests`,
      `npm run test:mine`, `npm run e2e`) and `npm run lint` still pass.
