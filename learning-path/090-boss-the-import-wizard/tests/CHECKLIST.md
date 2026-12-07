# Checklist: 090 Boss: The Import Wizard

- [ ] `python3 server.py` starts, and <http://localhost:8090> shows the wizard.
- [ ] Importing `samples/strava_export.csv` shows its types; mapping Run
      to `running` (km) and Ride to `cycling` (minutes) and importing
      adds 4 entries, listed at the bottom.
- [ ] Importing the same file again: 0 added, 4 updated, and still 4
      entries in the list.
- [ ] With "Remember" ticked, the next preview of that file fills in the
      metrics by itself.
- [ ] `samples/evening_walk.gpx` imports as one workout.
- [ ] A ZIP you make yourself (zip the `samples/` folder) imports its
      CSV.
- [ ] A file that isn't CSV, GPX or ZIP shows a clear message, not a crash.
