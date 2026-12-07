# Kiro skill map

This file lists every skill the Kiro tracker uses, grouped by area, with the
project files that show it in action. After that comes a **level-up** list:
skills Kiro doesn't use yet, but should.

Paths are relative to the repository root. The learning path teaches all of
this in `CURRICULUM.md`. The assignment numbers in brackets, like [31], show
where each skill is taught.

## What Kiro is, in one paragraph

Kiro is a personal tracker that runs on your own computer. Its parts:

- **Backend:** a Python program, `server.py`, uses only Python's standard
  library. It stores everything in one SQLite database file, `my_data.db`,
  and offers a JSON API under `/api/`.
- **Frontend:** a Vue 3 single-page app in `web/` talks to that API. There's
  no build step: the browser loads ES modules directly.
- **Imports:** data comes in from Strava, Garmin, GPX, TCX and CSV files.
  Strava can also sync through its OAuth API.
- **Terminal commands:** `app.py` logs data and `kiro.py` manages the
  background service. Kiro runs as a systemd user service on Linux.

## Languages and tools in use

| Area | What Kiro uses |
|------|----------------|
| Backend language | Python 3.11+, standard library only (no pip packages) |
| Database | SQLite through Python's `sqlite3` module |
| Web server | `http.server` (`ThreadingHTTPServer` + `BaseHTTPRequestHandler`) |
| Frontend | HTML, CSS (custom properties, grid, flexbox), JavaScript ES modules |
| UI framework | Vue 3.5, vendored as `web/vendor/vue.esm-browser.prod.js` (no npm, no bundler) |
| Operating system integration | Linux `/proc`, systemd user services, `journalctl`, `loginctl` |
| Version control | git, GitHub |
| Tests | **none yet**. See level-up |

---

## 1. Python language basics

| Skill | Where in Kiro |
|-------|---------------|
| Running a script, `if __name__ == "__main__"` | `server.py`, `app.py`, `kiro.py` [1, 11] |
| Variables, numbers, strings, f-strings | everywhere; e.g. `server.py` startup messages [2, 3] |
| `if` / `elif` / `else` | `store.aggregate`, `store.is_done` in `backend/store.py` [4] |
| Lists, `for` loops, `while` loops | `store.streaks`, `kiro.wait_until_up` [5, 6] |
| Functions, default arguments, keyword arguments | `store.list_entries(tracker=None, start=None, ...)` [7] |
| Dictionaries | `store.tracker_from_row`, the `LEGACY_TRACKERS` table in `backend/db.py` [8] |
| `None` and "optional" values | `store.aggregate` ignores `None`; `formatValue` in `web/js/util.js` [25] |
| Modules and imports, packages (`backend/__init__.py`) | `from backend import db, store` in `app.py` [11] |
| Exceptions: `try`/`except`/`raise`, custom exceptions | `StravaError` in `backend/strava.py`; the error mapping in `backend/api.py` [12, 46] |
| List, dict and set comprehensions | `db.column_names`, `importers.activities_preview` [14] |
| Sorting with `key=` and `lambda` | `store.sort_trackers` [15] |
| Classes and objects | `Request` and `Response` in `backend/api.py`, `Handler` [24] |
| Decorators | `@route("GET", "/api/trackers")` in `backend/api.py` [44] |
| Context managers (`with`, `@contextmanager`) | `db.open_db` [13, 36] |
| String methods and parsing | `importers.parse_duration`, `parse_number`, `kiro.decode_address` [3, 28] |
| Regular expressions (`re`) | `DATE_PATTERN`, `NAME_PATTERN` in `backend/api.py` and `backend/importers.py` [27] |

## 2. Python standard library

| Skill | Where in Kiro |
|-------|---------------|
| `pathlib` (paths, reading and writing files) | `ROOT = Path(__file__).resolve().parent` in `backend/db.py`, `kiro.py` [13] |
| `json` | `db.load_json` / `dump_json`; API bodies in `backend/api.py` [17] |
| `csv` | `importers.preview_csv`, `store.export_csv` [18] |
| `datetime` and `date` math (ISO dates, `timedelta`, UTC versus local time) | `store.streaks`, `importers.parse_when` [16, 28] |
| `argparse` with subcommands | `app.py`, `kiro.py`, `server.py` [19] |
| `urllib.parse` (query strings, URLs) | request parsing in `backend/api.py` [43] |
| `urllib.request` (HTTP client) | `strava.request_json`, `kiro.responds` [85] |
| `xml.etree.ElementTree` | `importers.parse_gpx`, `parse_tcx` [82] |
| `zipfile`, `io.BytesIO` | `importers.preview_zip` [83] |
| `math` (the haversine distance formula) | `importers.distance_between` [82] |
| `subprocess` | `kiro.run` (calls systemctl and journalctl) [89] |
| `os`, `signal` (processes, signals) | `kiro.command_kill`; `server.stop_on_terminate` [88] |
| `webbrowser` | `server.py --open`, `kiro open` [19] |

## 3. Data and storage (SQL and SQLite)

| Skill | Where in Kiro |
|-------|---------------|
| Creating tables, column types, defaults | `TABLES` in `backend/db.py` [31] |
| `INSERT` / `SELECT` / `UPDATE` / `DELETE` | `backend/store.py` (add_entry, update_entry, delete_entry) [31] |
| Parameterized queries (`?`): no SQL injection | every query in `backend/store.py` [32] |
| `WHERE`, `ORDER BY`, `LIMIT` / `OFFSET` (pagination) | `store.list_entries` [33] |
| Aggregates and `GROUP BY` | `store.list_trackers` (entry counts, first and last dates) [34] |
| `UNIQUE` constraints, `IntegrityError`, upserts (`ON CONFLICT ... DO UPDATE`) | `store.log`, `store.save_rules` [35] |
| Transactions: commit and rollback | `db.open_db` (commits on success, rolls back on error) [36] |
| Schema migrations (`ALTER TABLE ADD COLUMN`, `PRAGMA table_info`) | `NEW_COLUMNS` and `db.set_up` [37] |
| JSON stored in a text column | `trackers.settings`, `metrics.data` [38] |
| Indexes and partial unique indexes | `INDEXES` in `backend/db.py` (`metrics_by_source ... WHERE external_id IS NOT NULL`) [39] |
| Turning rows into dicts (`sqlite3.Row`) | `db.open_db`, `store.tracker_from_row` [31] |
| Creating the database automatically when missing | `db.open_db` (`is_new`) [37, 40] |
| Configuration through environment variables (`KIRO_DB`) | `backend/db.py` [40] |

## 4. Domain logic (the "brain")

| Skill | Where in Kiro |
|-------|---------------|
| Combining a day's entries (sum, average, max, min, last, count) | `store.aggregate`; `combine` in `web/js/util.js` [22] |
| Streaks (consecutive days) | `store.streaks` [23] |
| Grouping entries by day | `store.overview` [29] |
| Statistics (totals, averages, best day, goal days) | `store.overview` [30] |
| Scaling values to heat levels (goal, 90th percentile, min to max) | `heatScale` in `web/js/util.js` [26] |
| Metric kinds with different rules (yes/no, count, number) | `KINDS`, `DEFAULT_AGGREGATE` in `backend/store.py` and `web/js/util.js` [24, 30] |
| Undo (remembering how to reverse an action) | `toast(..., {undo})` in `web/js/views/TodayView.js` and `DayEditor.js` [75] |

## 5. Web backend and HTTP

| Skill | Where in Kiro |
|-------|---------------|
| HTTP requests and responses, methods, status codes, headers | `Handler` in `backend/api.py` [41, 42] |
| Serving a JSON API | `Response` in `backend/api.py` [42] |
| URL routing with patterns and parameters (`/api/entries/<id>`) | `ROUTES` and `route()` in `backend/api.py` [44] |
| Reading request bodies (`Content-Length`, JSON, raw uploads) | `Request` in `backend/api.py`; `/api/import/preview` [45] |
| Mapping errors to status codes (400 / 404 / 409 / 500 / 502) | the error handling in `Handler` [46] |
| Input validation and cleaning | `clean_name`, `clean_date`, `clean_settings` in `backend/api.py` [47] |
| Serving static files and single-page-app fallback | `Handler.serve_file` [41, 49] |
| Redirects (302) | the Strava connect and callback routes [86] |
| Threads: one per request (`ThreadingHTTPServer`) | `server.py` [50] |
| Port binding, "address already in use" | `server.py` (`EADDRINUSE`) [88] |
| Shutting down cleanly on signals (SIGTERM, Ctrl+C) | `server.stop_on_terminate` [88] |

## 6. Security

| Skill | Where in Kiro |
|-------|---------------|
| Listening on localhost only | `ThreadingHTTPServer(("127.0.0.1", port), ...)` in `server.py` [48] |
| Blocking DNS rebinding with a `Host` header check | `host_name()` and its check in `backend/api.py` [48] |
| Blocking cross-site requests with a custom header (`X-Kiro: 1`) | `backend/api.py`, `web/js/api.js` [48] |
| Blocking path traversal in static files | `Handler.serve_file` (`resolve()` + `is_relative_to`) [49] |
| Limiting upload size (500 MB unzipped) | `importers.preview_zip` [83] |
| Keeping secrets out of responses | `strava.status` never returns the secret [86] |
| Never building HTML from user text | `AppIcon` only uses `v-html` with the built-in icon set [65] |

## 7. Frontend: HTML and CSS

| Skill | Where in Kiro |
|-------|---------------|
| HTML document structure, `<meta viewport>`, semantic elements | `web/index.html`; `<nav>`, `<main>`, `<section>`, `<header>` in the views [51] |
| CSS selectors, the box model, cascade and specificity | `web/styles.css` (the `.segmented.layout_switch` specificity fix) [52] |
| CSS custom properties (design tokens), `rgb(var(--rgb) / 30%)` | section 1 of `web/styles.css` [52, 72] |
| Flexbox | `.page_header`, `.date_controls` [53] |
| CSS grid (`auto-fill`, `minmax`, `grid-auto-flow: column`) | `.card_grid`, `.cell_grid`, `.heatmap_grid` [53, 71] |
| Responsive design with media queries (sidebar becomes a bottom bar) | section 12 of `web/styles.css` [77] |
| Transitions and keyframe animations | `.metric_cell.pop`, `@keyframes cell_pop` [75] |
| Styling form controls (the `.switch` toggle made from a checkbox) | `web/styles.css` [63] |
| Inline SVG icons | `web/js/icons.js`, `AppIcon.js` [65] |

## 8. Frontend: JavaScript

| Skill | Where in Kiro |
|-------|---------------|
| Variables, functions, arrow functions, template literals | `web/js/util.js` [54] |
| Arrays and objects, `map` / `filter` / `reduce` / `find` | `heatScale`, `combine` in `util.js` [55] |
| ES modules (`import` / `export`, `type="module"`) | every file in `web/js/` [56] |
| The DOM and events (event delegation on `document`) | `components/Tooltip.js` [57, 74] |
| `fetch`, `async` / `await`, promises, error handling | `web/js/api.js` [58] |
| Dates in JavaScript (ISO strings, local-time pitfalls) | `isoDate`, `addDays`, `formatTime` in `util.js` [59] |
| Timers (`setTimeout` / `setInterval`) and closures | toast timing; the tooltip check timer [74, 75] |
| `localStorage` | the Cards / Cells choice in `views/TodayView.js` [79] |
| `Intl` / `toLocaleString` formatting | `formatNumber`, `formatTime` in `util.js` [59] |

## 9. Vue 3

Kiro uses Vue with no build step: one vendored file, components written as
objects with template strings (the Options API). At your request, the path
teaches the full, standard Vue toolchain instead, and every Vue handout shows
how Kiro writes the same thing:

| Full-toolchain skill | Kiro's no-build equivalent | Taught in |
|----------------------|----------------------------|-----------|
| npm, `package.json`, Vite dev server and production build | `web/vendor/vue.esm-browser.prod.js` loaded from `index.html` | [61, 70] |
| Single-file components (`.vue`: template, script, style) | `web/js/components/*.js` with `template:` strings | [61] |
| Composition API (`<script setup>`, `ref`, `computed`, `watch`) | Options API (`data`, `computed`, `watch`, `methods`) | [63, 64] |
| `defineProps`, `defineEmits`, `defineModel` | `props:`, `emits:` options | [65, 66] |
| Pinia stores | `web/js/store.js` (`reactive`) | [68] |
| Vue Router | `readHash` in `main.js` | [69] |
| Composables (`useToast()`, `useStoredSetting()`) | helper functions and mixins of methods | [75, 79] |
| Vue DevTools | none | [64] |
| Vitest + Vue Test Utils, ESLint | none | [65, 95] |

Vue skills Kiro shows directly:


| Skill | Where in Kiro |
|-------|---------------|
| `createApp`, mounting, templates in strings | `web/js/main.js` [61] |
| Template syntax: `{{ }}`, `v-if`, `v-for`, `:class`, `:style`, `v-bind` | every view [61, 62] |
| Events (`@click`, `.prevent`) and forms (`v-model`, `.number`) | `MetricEditor.js`, `EntryForm.js` [63] |
| Computed properties and watchers | `TodayView.cards`, the `MetricEditor` `form.kind` watcher [64] |
| Components, props, `emits` | `EntryForm.js` (`save`, `cancel`) [65, 66] |
| Slots (named and default) | `components/Modal.js` (`#title`, `#footer`) [67] |
| A shared reactive store | `web/js/store.js` (`reactive`, `state.version`) [68] |
| Hash-based routing | `readHash` in `main.js` [69] |
| Dynamic components (`<component :is>`) and `:key` to remount | `main.js` [69] |
| Template refs and `$nextTick` | `EntryForm.addTime`, `Heatmap.mounted` [70, 80] |
| Lifecycle hooks (`mounted`, `unmounted`) | `Tooltip.js` [74] |

## 10. Data visualization and UX

| Skill | Where in Kiro |
|-------|---------------|
| A calendar heatmap (weeks as columns, month labels, legend) | `components/Heatmap.js` [71, 80] |
| A month grid with numbers in the cells | `components/MonthGrid.js` [73] |
| Heat levels and one-hue color scales | `heatScale` in `util.js`; `.hcell.l0`–`.l4` in CSS [26, 72] |
| Tooltips (and not leaving them stuck) | `components/Tooltip.js` [74] |
| Toasts with undo | `components/Toast.js`, `store.toast` [75] |
| Accessibility: labels, `aria-pressed`, `role`, `:focus-visible`, keyboard use | across the components [76] |
| Color contrast (checking the palette is readable) | the `PRESET_COLORS` comment in `util.js` [78] |
| Remembering UI choices | `localStorage` layout choice [79] |

## 11. Data import and integrations

| Skill | Where in Kiro |
|-------|---------------|
| Detecting a file's format and parsing CSV exports | `importers.preview_csv`, `guess_columns` [81] |
| Parsing GPX and TCX (XML, namespaces) and distance from GPS points | `importers.parse_gpx`, `parse_tcx` [82] |
| ZIP archives | `importers.preview_zip` [83] |
| Preview, then map, then commit; remembered mapping rules | `importers.activities_preview`, `save_rules` [84] |
| Idempotent re-imports (upsert by external ID) | `importers.save_activities` [84] |
| Calling a JSON web API, pagination, rate limits (429) | `strava.sync`, `request_json` [85] |
| OAuth 2 authorization code flow and token refresh | `strava.authorize_url`, `finish_connect`, `access_token` [86] |

## 12. Tooling and operations

| Skill | Where in Kiro |
|-------|---------------|
| Terminal command design (help text, exit codes, clear errors) | `app.py`, `kiro.py` [19, 88] |
| Processes, PIDs, signals, ports (`/proc/net/tcp`) | `kiro.listening_sockets`, `socket_owners`, `command_kill` [88] |
| systemd user services, unit-file quoting, journald logs | `kiro.unit_text`, `unit_quote`, `command_logs` [89] |
| Git: commits, branches, pull and push, `.gitignore` | the repo history; `.gitignore` [87] |
| Documentation (README, header comments in every file) | `README.md`; the header block in each file [all] |

---

## Level-up: what Kiro lacks but should have

All of these fit Kiro's stack (Python standard library, SQLite, Vue, Linux). The final unit adds them to the rebuilt project.

| Skill | Why Kiro needs it | Taught in |
|-------|-------------------|-----------|
| **Automated tests** (`unittest` for Python, `node --test` for JavaScript) | Kiro has no tests; every change was checked by hand | [21] then everywhere; [95] |
| **API tests** (start the server on a temporary database and send real requests) | Catches broken routes and status codes | [50, 95] |
| **Browser (end-to-end) tests** with Playwright | Catches UI bugs like the stuck tooltip automatically | [60, 95] |
| **Continuous integration** (GitHub Actions runs the tests on every push) | Tests that run themselves | [95] |
| **Consistent error handling and logging** (the `logging` module, not `print`) | Messages are plain `print`s and can't be filtered | [96] |
| **Schema versioning** (`PRAGMA user_version`) | Kiro's upgrades are column-by-column checks; a version number scales better | [37, 96] |
| **Security headers** (Content-Security-Policy, `X-Content-Type-Options`) | Extra protection if text ever gets into HTML | [97] |
| **Request size limits and rate limiting** | The JSON API accepts any body size | [97] |
| **Performance measurement** (`timeit`, `EXPLAIN QUERY PLAN`, avoiding one query per row) | `overview` runs one query per metric | [39, 98] |
| **Backups and restore** (`sqlite3` backup API, scheduled export) | Your data lives in one file | [99] |
| **Version-control hygiene** (personal data out of git; small commits) | `my_data.db` is committed to the repository | [87, 99] |
| **Accessibility audit** (keyboard-only walk-through, contrast checks, screen-reader labels) | Some controls rely on hover | [76, 78, 100] |
| **Time zones done right** (store the local date on purpose, test around midnight) | Date bugs hide in UTC versus local time | [59, 94] |
| **Type hints** (standard-library `typing`, checked by reading only; no extra tools) | Makes function contracts explicit | [24, 96] |
| **A frontend build toolchain** (Vite, single-file components, Pinia, Vue Router, Vitest, ESLint) | Kiro's no-build setup is simple, but has no component tests, linting or production bundle | [61–70, 91, 95, 98] |
