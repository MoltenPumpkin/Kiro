# Kiro

A small personal tracker: log habits, counts and measurements, see them as
heatmaps, and bring in workouts from Strava, Garmin and spreadsheets. It's a
stand-in until the full cross-platform Kiro is ready, so it is built to be
simple to run and easy to move away from. Everything lives in one SQLite
file, `my_data.db`, and can be exported to JSON or CSV at any time.

## Contents

- [Running it](#running-it)
- [Always running: the `kiro` command (Linux)](#always-running-the-kiro-command-linux)
- [Stopping Kiro and freeing a port](#stopping-kiro-and-freeing-a-port)
- [The database file](#the-database-file)
- [Command-line tool](#command-line-tool)
- [Command cheat sheet](#command-cheat-sheet)
- [What you can track](#what-you-can-track)
- [Importing data](#importing-data)
- [How it's built](#how-its-built)

## Running it

You need **Python 3.11 or newer**. Nothing needs installing: the backend uses
only Python's standard library, and Vue comes bundled in `web/vendor/`.

Check your version with:

```bash
python3 --version
```

On Windows, the command is usually `python` or `py` instead of `python3`. Use
whichever one `--version` works with in every command below.

### Start the server

Open a terminal in the Kiro folder (the one with `server.py` in it):

```bash
cd path/to/Kiro
```

Start Kiro:

```bash
python3 server.py
```

It prints where it's running and which database file it's using:

```
Kiro is running at http://localhost:8000
Database: /home/you/Kiro/my_data.db
Press Ctrl+C to stop.
```

Open http://localhost:8000 in your browser. The terminal has to stay open;
closing it stops Kiro. The server only accepts connections from your own
computer, never from others on your network.

Options can be combined:

| Option         | What it does                                  | Example                                |
|----------------|-----------------------------------------------|----------------------------------------|
| `--open`       | also opens Kiro in your browser               | `python3 server.py --open`             |
| `--port N`     | use port N instead of 8000                    | `python3 server.py --port 8001`        |
| `--help`       | lists the options                             | `python3 server.py --help`             |

Use `localhost` in the address, not `127.0.0.1`. They're the same computer,
but Strava only sends you back to the address you registered (`localhost`).

### Run it in the background

On Linux, the `kiro` command keeps Kiro running all the time, through
restarts. See the next section.

To keep it running only until the computer restarts (Linux and macOS):

```bash
nohup python3 server.py > kiro.log 2>&1 &
```

Its messages go to `kiro.log`. Since it has no window, stop it the way
[Stopping Kiro](#stopping-kiro-and-freeing-a-port) describes.

On Windows (PowerShell), this starts it without a window:

```powershell
Start-Process python -ArgumentList "server.py" -WindowStyle Hidden
```

## Always running: the `kiro` command (Linux)

`kiro.py` is a terminal command that does three jobs:
- runs Kiro in the background through **systemd**, Linux's service manager,
  so it starts by itself and restarts if it crashes;
- shows and frees **ports**;
- runs the data commands from `app.py`.

### Set it up (once)

1. Add the `kiro` command, so it works from any folder. Run this from the
   Kiro folder:

   ```bash
   python3 kiro.py link
   ```

   That puts a link at `~/.local/bin/kiro`. If it says that folder isn't on
   your PATH, add this line to the end of `~/.bashrc`, then open a new
   terminal:

   ```bash
   export PATH="$HOME/.local/bin:$PATH"
   ```

2. Stop any Kiro you started by hand (Ctrl+C in its terminal), then install
   the background service:

   ```bash
   kiro install
   ```

   Kiro now runs at http://localhost:8000 and starts by itself every time you
   log in.

3. Optional: to have it start when the computer starts, even before anyone
   logs in, use this instead:

   ```bash
   kiro install --boot
   ```

   Add `--port 8001` (or any port) to either one to use another port.

Running `kiro install` again updates the service. Do that after moving the
Kiro folder or to change the port.

### Every command

| Command | What it does |
|---------|--------------|
| `kiro` | Dashboard: whether the service is running and answering, its address, how it starts, and every running Kiro server |
| `kiro status` | The same, plus where the service file, database and `kiro` command are |
| `kiro install [--port N] [--boot]` | Run Kiro in the background from now on (see above) |
| `kiro uninstall` | Stop it and stop it from starting by itself. Your data isn't touched |
| `kiro start` | Start the background service (if you stopped it) |
| `kiro stop` | Stop it until you start it, log in again or restart |
| `kiro restart` | Restart it. Do this after updating Kiro (for example after `git pull`) |
| `kiro logs` | Its last 50 messages: each page request, and any errors |
| `kiro logs -f` | Keep showing new messages as they happen (Ctrl+C to quit) |
| `kiro logs -n 200` | The last 200 messages |
| `kiro open` | Open Kiro in your browser |
| `kiro ports` | Every port your programs are listening on, which program, and its command. Kiro servers show as `kiro` |
| `kiro ports --all` | Include other users' and the system's ports (their programs show only with `sudo`) |
| `kiro kill PORT` | Stop whatever is listening on that port and free it. If it's the background service, it's stopped properly so it doesn't restart |
| `kiro kill PORT --force` | Force a program that won't stop |
| `kiro log ...`, `kiro metrics`, `kiro show ...`, `kiro export ...` | The data commands, exactly as in [Command-line tool](#command-line-tool) (for example `kiro log water`) |
| `kiro help` | List the commands; `kiro install --help` and so on for each one |
| `kiro unlink` | Remove the `kiro` command (Kiro itself stays) |

Without the link, every command also works as `python3 kiro.py ...` from the
Kiro folder.

Example of `kiro ports`:

```
  PORT      PID  PROGRAM          ADDRESS                COMMAND
  8000     4821  kiro             127.0.0.1              /usr/bin/python3 /home/you/Kiro/server.py --port 8000
  5432     1290  postgres         127.0.0.1, ::1         /usr/lib/postgresql/16/bin/postgres -D ...
```

### Good to know

- **"Port 8000 is already in use"** when you run `python3 server.py`:
  the background copy is already running. Just open
  http://localhost:8000, or run `kiro stop` first if you want to run it by
  hand (for example to see its messages in the terminal).
- **Several Kiro copies?** `kiro` lists every running Kiro server, whether
  started by hand or by the service, so you can see what's running before
  you start another.
- **It crashed?** `kiro` shows "crashed", and `kiro logs` shows why. Kiro
  restarts after a crash by itself, 3 seconds later; if it keeps failing,
  systemd stops retrying until you run `kiro restart`.
- **Using another database file:** set `KIRO_DB` when you install
  (`KIRO_DB=/path/to/file.db kiro install`) and the service uses that file.
- **What `install` creates:** a single file,
  `~/.config/systemd/user/kiro.service`. `kiro uninstall` removes it. With
  `--boot` it also turns on "lingering" for your user. That lets your user
  services start at boot; `kiro uninstall` tells you how to turn it off.
- This needs systemd, which nearly every Linux desktop and server has.
  It doesn't work inside most containers or under WSL 1. `kiro ports` and
  `kiro kill` work everywhere on Linux.

## Stopping Kiro and freeing a port

**In the terminal where it's running**, press **Ctrl+C**. That stops it and
frees the port straight away.

Don't use Ctrl+Z on Linux or macOS. It only *pauses* the program, and the
port stays taken. If you already did, type `fg` and press Enter to bring it
back, then press Ctrl+C.

If you start Kiro while another copy is still running, it says so:

```
Port 8000 is already in use, probably by Kiro running somewhere else.
```

You can open http://localhost:8000 and use the copy that's already running.
Or start this one on another port with `--port 8001`. Or stop the other copy
using the steps below.

### Linux and macOS

On Linux, the quickest way is the `kiro` command from the section above:
`kiro ports` lists them, and `kiro kill 8000` frees one. These standard
commands work on macOS too:

1. Find what's using the port (change 8000 to your port):

   ```bash
   lsof -nP -iTCP:8000 -sTCP:LISTEN
   ```

   You get a line like the one below. The number under PID is the program's
   ID. No output means the port is already free.

   ```
   COMMAND   PID  USER  FD  TYPE  DEVICE  SIZE/OFF  NODE  NAME
   python3   4821 you   3u  IPv4  ...     0t0       TCP   127.0.0.1:8000 (LISTEN)
   ```

2. Stop it, using that PID:

   ```bash
   kill 4821
   ```

3. Only if it's still there after a few seconds (check with step 1 again),
   force it:

   ```bash
   kill -9 4821
   ```

Shortcut: stop whatever is using port 8000 in one go:

```bash
kill $(lsof -t -iTCP:8000 -sTCP:LISTEN)
```

Or stop every running Kiro server, whatever its port:

```bash
pkill -f server.py
```

On Linux, `fuser` can do the same in one step:

```bash
fuser -k 8000/tcp
```

If `lsof` lists nothing but the port still seems taken, the program may
belong to another user. Run the same command with `sudo` in front.

### Windows

In **PowerShell**:

1. Find the program using the port:

   ```powershell
   Get-NetTCPConnection -LocalPort 8000 -State Listen | Select-Object OwningProcess
   ```

2. Stop it, using the number shown (the process ID):

   ```powershell
   Stop-Process -Id 4821
   ```

   Or both steps in one go:

   ```powershell
   Get-NetTCPConnection -LocalPort 8000 -State Listen | ForEach-Object { Stop-Process -Id $_.OwningProcess }
   ```

In **Command Prompt** (cmd):

1. Find the program using the port. The last number on the LISTENING line is
   the process ID:

   ```bat
   netstat -ano | findstr :8000
   ```

2. Stop it:

   ```bat
   taskkill /PID 4821 /F
   ```

## The database file

All your data is in one file, `my_data.db`, in the Kiro folder.

**You don't need one to start.** If the file doesn't exist, Kiro makes a new,
empty one the moment it needs it, when the server starts or when you run
`app.py`. If you delete it while Kiro is running, the next action makes a new
empty one too. The server's startup message says `(new and empty)` when that
happens.

Opening an older `my_data.db` upgrades it in place. Kiro adds the newer
columns and tables and leaves your existing rows unchanged.

| To ...                         | Do this                                                                 |
|--------------------------------|-------------------------------------------------------------------------|
| Back it up                     | Download **Backup (JSON)** on the Entries page, `python3 app.py export backup.json`, or copy `my_data.db` while Kiro is stopped |
| Restore a backup               | Drop the `.json` file on the Import page                                 |
| Start over with no data        | Stop Kiro, delete (or rename) `my_data.db`, start Kiro again             |
| Use a different file           | Set `KIRO_DB` to its path (below)                                        |

Deleting `my_data.db` can't be undone. Rename it (for example to
`my_data.old.db`) if you might want it back.

`KIRO_DB` makes Kiro use another file, which is handy for trying things on a
copy. If the file or its folder doesn't exist, it's created.

Linux and macOS (for that one command):

```bash
KIRO_DB=/path/to/test.db python3 server.py
```

Windows PowerShell (for the rest of that window):

```powershell
$env:KIRO_DB = "C:\path\to\test.db"
```

```powershell
python server.py
```

Windows Command Prompt:

```bat
set KIRO_DB=C:\path\to\test.db
```

```bat
python server.py
```

## Command-line tool

`app.py` logs and reads data without opening the page. It works whether or
not the server is running.

| Command | What it does |
|---------|--------------|
| `python3 app.py metrics` | List your metrics with their kind, unit and number of entries |
| `python3 app.py log NAME` | Log the usual amount for today: a count adds its step (usually 1); a yes/no metric becomes "yes" |
| `python3 app.py log NAME VALUE` | Log a value: counts add it, numbers set it. For yes/no, `0` clears the day back to "no" |
| `python3 app.py show` | Print the 20 most recent entries |
| `python3 app.py show NAME --limit 50` | The 50 most recent entries of one metric |
| `python3 app.py export FILE.json` | Save a full backup (every metric and entry) |
| `python3 app.py --help` | List the commands; `python3 app.py log --help` and so on for each one |

Options for `log`:

| Option | Meaning | Example |
|--------|---------|---------|
| `--date YYYY-MM-DD` | log on another day (default today) | `--date 2026-12-05` |
| `--time HH:MM` | give the entry a time (24-hour) | `--time 07:30` |
| `--notes "text"` | add a note | `--notes "leg day"` |

Examples:

```bash
python3 app.py log water
```

```bash
python3 app.py log weight 80.5
```

```bash
python3 app.py log meditate --date 2026-12-05
```

```bash
python3 app.py log lift 1 --time 18:00 --notes "leg day"
```

Metric names are the ones the Metrics page shows (capitals don't matter).
`app.py` can't create metrics: add them on the Metrics page first.

## Command cheat sheet

| I want to ... | Command |
|---------------|---------|
| Run Kiro in the background, always (Linux) | `python3 kiro.py link`, then `kiro install` |
| Is it running? | `kiro` |
| Restart it after updating | `kiro restart` |
| See its messages | `kiro logs -f` |
| List ports in use and their programs (Linux) | `kiro ports` |
| Free a port (Linux) | `kiro kill 8000` |
| Stop running it in the background | `kiro uninstall` |
| Start Kiro by hand | `python3 server.py` |
| Start it and open the browser | `python3 server.py --open` |
| Start it on another port | `python3 server.py --port 8001` |
| Stop it | **Ctrl+C** in its terminal |
| See what's using port 8000 (Linux/macOS) | `lsof -nP -iTCP:8000 -sTCP:LISTEN` |
| Stop whatever is on port 8000 (Linux/macOS) | `kill $(lsof -t -iTCP:8000 -sTCP:LISTEN)` |
| Stop every Kiro server (Linux/macOS) | `pkill -f server.py` |
| See what's using port 8000 (Windows) | `netstat -ano \| findstr :8000` |
| Stop a program by its ID (Windows) | `taskkill /PID <id> /F` |
| Log something | `python3 app.py log water` |
| Back up | `python3 app.py export backup.json` |
| Start fresh | stop Kiro, delete `my_data.db`, start Kiro |

## What you can track

Each metric has a **kind**:

| Kind     | Logged as                        | Example            |
|----------|----------------------------------|--------------------|
| Yes / No | one tap marks the day done; days left empty count as "no" | meditate, no sugar |
| Count    | taps that add up (+1, +250 ...)  | water, push-ups    |
| Number   | a measured value                 | weight, sleep      |

When a day has several entries, the metric's setting decides how they combine:
add up, average, highest, lowest, latest or number of entries.

A metric can also have:
- a unit;
- a daily goal: the heatmap and the progress bar measure against it;
- an icon and a color;
- **"Show each day's number in its square"**: Insights then shows a month
  calendar with each day's value written in it, instead of the year heatmap.
  The `#` button on Insights switches this too.

## Pages

- **Today**: one card per metric, for quick logging. There are Mark done
  buttons, a +/− counter or a number box, plus a 14-day strip. Click any
  square or the pen to open that day's entries. The **Cards / Cells** switch
  at the top changes to a compact view instead. That view shows each metric
  as one small square with its icon, colored by the day's value, with the
  number in its corner. Click a square to log: yes/no toggles done, a count
  adds one step, and a number opens the day so you can type it.
  Right-click a square to open the day's entries.
- **Insights**: a year heatmap (or month calendars with numbers) and stats
  for each metric: totals, averages, best day, streaks, goal days.
- **Entries**: every entry, filtered by metric, source or date. It also has
  the CSV and JSON backup downloads.
- **Import**: Strava sync, file imports and import history.
- **Metrics**: add, edit, reorder and delete metrics.

Changes can be undone from the message at the bottom of the screen.

## Importing data

Drop files on the Import page. Nothing is saved until you have checked the
preview and pressed Import.

| File | From |
|------|------|
| `.zip` or `activities.csv` | Strava's "Download your data" export |
| `.csv` | Garmin Connect, Activities → All Activities → Export CSV |
| `.gpx`, `.tcx` | a single activity from Garmin, Strava or most other apps |
| any other `.csv` | your own spreadsheet: pick the date, value and notes columns |
| `.json` | a Kiro backup |

For workouts, you choose which metric each activity type goes into and what
to log from it:
- one per activity;
- distance, in km or miles;
- minutes;
- hours;
- calories;
- climbing.

Kiro remembers your choices for next time. Activities keep their original ID,
so importing the same export again updates them rather than adding
duplicates.

FIT files aren't supported yet; export GPX or TCX instead.

### Strava sync

1. Create an API application at https://www.strava.com/settings/api. Any name
   and website will do; set **Authorization Callback Domain** to `localhost`.
2. On Kiro's Import page, paste the Client ID and Client Secret and press Save.
3. Press **Connect to Strava** and approve. Open Kiro at
   `http://localhost:8000`, not `127.0.0.1`, so Strava can send you back.
4. Press **Sync new activities** whenever you like. **Full sync** fetches your
   whole history again.

The keys and tokens are kept in your own `my_data.db` and only sent to
Strava.

### Garmin

Garmin has no API for personal use. Use the file exports above instead.

## How it's built

```
server.py            starts the web server (python3 server.py)
app.py               command-line tool for data (log, show, export ...)
kiro.py              the `kiro` command: background service, ports, data
backend/
    db.py            database file, tables, upgrades of older databases
    store.py         metrics, entries, daily totals, streaks, stats, export
    importers.py     reading Strava / Garmin / GPX / TCX / CSV / backup files
    strava.py        Strava sign-in and activity sync
    api.py           the JSON API the page talks to, and serving web/
web/
    index.html       the one HTML page
    styles.css       all the styling
    js/main.js       starts the Vue app: navigation and popups
    js/views/        one file per page
    js/components/   heatmap, month calendar, editors, popups ...
    js/store.js      shared state (metrics list, open popups, messages)
    js/api.js        calls to the backend
    js/util.js       dates, numbers, colors, heatmap levels
    js/icons.js      the icon set
    vendor/          Vue 3 (no build step needed)
```

The frontend is plain Vue 3 with no build step, which makes it easy to move
into a real Vue project later. The backend is a JSON API under `/api/`, so a
future desktop or mobile app can talk to the same endpoints.

### Database

`metrics` holds one row per entry: tracker, date, time, value, data, notes.
The upgrade added two columns to it, `source` (manual, strava, garmin ...)
and `external_id` (the activity's ID in that app).

`trackers` gained `icon`, `kind`, `unit` and `settings`.

New tables:
- `connections`: Strava keys;
- `imports`: import history;
- `import_rules`: remembered activity mappings.
