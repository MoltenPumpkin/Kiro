"""
===============================================================================
 backend  -  Kiro's Python backend
===============================================================================

 The backend owns the database and answers the web page's requests. It uses
 only Python's standard library, so there is nothing to install.

   db.py         opens my_data.db, creates the tables and upgrades older
                 versions of the database in place
   store.py      everything you can do with metrics and entries: create,
                 edit, delete, quick logging, daily totals, streaks, export
   importers.py  reads files from other apps (Strava, Garmin, GPX, TCX,
                 any CSV, Kiro backups) and saves them as entries
   strava.py     connects to your Strava account and downloads activities
   api.py        the web server: turns HTTP requests into calls to the
                 modules above, and serves the page in web/

 server.py (one folder up) starts it all.
===============================================================================
"""
