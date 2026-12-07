# Kiro learning path: curriculum

100 small, hands-on assignments in 10 units. Each one teaches **one new
concept** through a playful mini-build, and reuses earlier ones so they
stick. By unit 10 you rebuild a simplified Kiro, then improve it with the
skills Kiro itself is missing (see `SKILL_MAP.md`).

**Types:**
- **Build:** an empty scaffold with only file stubs, function signatures and
  TODO comments.
- **Extend:** working code that you add a feature to.
- **Debug:** code with a stated number of planted bugs. The bugs get subtler
  over time.
- **Refactor:** working but messy code that you improve without breaking the
  checks.

**Boss levels:** assignments 10, 20 … 100 each combine their unit into a
mini-version of a real Kiro feature.

## Ground rules

- **One new concept per assignment.** The "Reuses" column lists earlier
  assignment numbers, so you can always look back.
- **Self-contained folders.** Every assignment has its own starter. Nothing
  depends on another assignment's folder.
- **Checks you run yourself.**
  - Python assignments: `python3 -m unittest` (built into Python, nothing to
    install).
  - Plain JavaScript (unit 6): `node --test` (built into Node.js 18 and newer).
  - Vue assignments (unit 7 onward): `npm test`, which runs Vitest with Vue
    Test Utils. Each folder has its own `package.json` with exact versions;
    run `npm install` once in it.
  - Pages in a real browser (assignment 57 onward, where needed): Playwright
    for Python, pinned to one version. Installed once, in assignment 57.
  - Things a program can't judge, like whether a layout looks balanced: a
    `CHECKLIST.md`.
- **Debug bug counts** start at 1 obvious bug (assignment 8) and grow to 4
  subtle ones (assignment 94). The count is always stated in the handout.

Times are estimates for a beginner.

---

## Unit 1: First steps in Python (1–10)

Run programs, store values, make decisions and repeat things, all in the
terminal. The boss is a tiny quick-log program, like Kiro's very first
version.

| # | Folder | New concept | Reuses | Type | The fun build | Time |
|---|--------|-------------|--------|------|---------------|------|
| 1 | `001-hello-habit-hamster` | Running a Python program and changing one line (`print`) | — (first one) | Build | Wake up Hammy the habit hamster and change what it squeaks | 20 min |
| 2 | `002-water-bottle-math` | Variables and arithmetic (`+ - * /`, `//`, `%`) | 1 | Build | Work out how many bottles of water you still need to hit 2 liters | 20 min |
| 3 | `003-name-tag-nebula` | Strings and f-strings (formatting numbers) | 1, 2 | Build | Print glowing crew badges for a space station | 25 min |
| 4 | `004-goalie-of-good-habits` | `if` / `elif` / `else` and comparisons | 2, 3 | Extend | A goalie that judges your day: missed, saved, or goal smashed | 25 min |
| 5 | `005-ask-the-oracle-owl` | Reading input with `input()` and converting types (`int`, `float`) | 3, 4 | Build | An owl asks how you slept and gives a wise verdict | 30 min |
| 6 | `006-snack-stack-lists` | Lists: creating, indexing, `append`, `len` | 3, 5 | Build | Keep a stack of snacks and report the first, last and count | 30 min |
| 7 | `007-loop-de-loop-bakery` | `for` loops and adding up (accumulators) | 2, 6 | Build | Total a week of cookie batches and find the busiest day | 30 min |
| 8 | `008-the-dictionary-of-moods` | Dictionaries: keys, values, lookups, `.get` | 6, 7 | Debug (1 obvious bug) | A mood-to-emoji translator that crashes on one mood | 30 min |
| 9 | `009-function-junction-diner` | Functions: parameters, `return`, calling | 4, 7, 8 | Build | A diner that turns orders into receipts with reusable functions | 35 min |
| 10 | `010-boss-habit-hamster-hq` | **Boss:** a quick-log program for several metrics | 3, 4, 5, 7, 8, 9 | Build | Hammy asks about each habit, keeps totals in a dict and prints a goal report (a mini `app.py log`) | 45 min |

## Unit 2: Programs that remember (11–20)

Loops that wait, code split into modules, errors handled kindly, files,
dates and JSON. The boss is a pocket tracker that saves to a file and has
real subcommands, like `app.py`.

| # | Folder | New concept | Reuses | Type | The fun build | Time |
|---|--------|-------------|--------|------|---------------|------|
| 11 | `011-while-the-kettle-boils` | `while` loops, `break` and `continue` | 4, 5, 7 | Extend | A command loop that keeps taking orders until you type `quit`; add an `undo` command | 30 min |
| 12 | `012-modules-moving-day` | Modules and `import` (`if __name__ == "__main__"`) | 9, 11 | Refactor | Move a one-file program's helpers into their own module without changing its output | 35 min |
| 13 | `013-exception-expedition` | Exceptions: `try` / `except` / `raise` | 5, 9, 11 | Extend | Make an explorer's log survive bad input ("twelve" steps) and explain the problem | 35 min |
| 14 | `014-the-diary-in-the-drawer` | Reading and writing text files with `pathlib` and `with` | 6, 9, 13 | Build | A secret diary that appends lines to a file and reads them back | 35 min |
| 15 | `015-comprehension-compression-co` | List and dict comprehensions | 6, 7, 8 | Refactor | Squash long loops in a packing-list program into one-liners | 35 min |
| 16 | `016-sorting-hat-for-snacks` | Sorting with `sorted`, `key=` and `lambda` | 6, 8, 15 | Extend | Sort snacks by rating, then name; add "sort by price, cheapest first" | 35 min |
| 17 | `017-calendar-time-machine` | Dates: `date`, `timedelta`, ISO strings (`YYYY-MM-DD`) | 3, 9, 13 | Build | A time machine that tells you the day of the week and days until any date | 40 min |
| 18 | `018-json-jar-of-secrets` | JSON: `json.dumps` / `json.loads`, saving data | 8, 14 | Debug (1 bug) | A jar that saves your high scores, but forgets them on restart | 35 min |
| 19 | `019-command-line-kitchen` | `argparse`: arguments, options and subcommands | 9, 12, 13 | Build | `kitchen.py bake cake --layers 3` and other kitchen commands, with `--help` for free | 40 min |
| 20 | `020-boss-the-pocket-tracker` | **Boss:** a file-backed tracker command | 11–19 | Build | `tracker.py log water 2`, `show`, `export`: entries with dates saved as JSON (a mini `app.py`) | 60 min |

## Unit 3: The brain: logic and tests (21–30)

You write your own tests, then build the logic Kiro uses to turn raw entries
into meaning: daily values, streaks, heat levels and statistics. The boss is
a mini `store.overview`.

| # | Folder | New concept | Reuses | Type | The fun build | Time |
|---|--------|-------------|--------|------|---------------|------|
| 21 | `021-test-pilot-academy` | Writing tests with `unittest` (`assertEqual`, `assertRaises`) | 9, 13, 17 | Extend | Add test cases to a flight-check suite until every rule is covered | 40 min |
| 22 | `022-function-vending-machine` | Functions as values (a dict of functions) | 8, 9, 21 | Extend | A vending machine of ways to combine a day's numbers (sum, average, max…); add "latest" and "count" | 40 min |
| 23 | `023-the-case-of-the-broken-streak` | Algorithms over dates (walking back day by day) | 7, 17, 21 | Debug (2 bugs) | A streak counter that miscounts across month ends and today/yesterday | 45 min |
| 24 | `024-class-act-metrics` | Classes: `__init__`, attributes, methods | 9, 22 | Build | A `Metric` class (name, kind, unit, goal) that formats and judges its own values | 45 min |
| 25 | `025-sock-drawer-sorting` | Grouping with `dict.setdefault` / `defaultdict` | 8, 15, 22 | Refactor | Tidy a tangled program that groups entries by day into clean grouping code | 40 min |
| 26 | `026-thermometer-of-effort` | Scaling numbers into levels (clamping, percentiles) | 15, 16, 22 | Extend | Turn daily values into heat levels 0–4; add "relative to your goal" mode | 45 min |
| 27 | `027-regex-rodeo` | Regular expressions (`re.fullmatch`, groups) | 3, 13, 21 | Build | Lasso valid names, dates, colors (`#a1b2c3`) and times out of a herd of strings | 45 min |
| 28 | `028-the-date-that-wasnt` | Parsing dates in many formats (`strptime`, trying formats in turn) | 13, 17, 27 | Debug (2 bugs) | A date reader that mixes up 03/04 (March or April?) and chokes on time zones | 45 min |
| 29 | `029-comma-chaos-cleanup` | The `csv` module (reading and writing) | 14, 15, 25 | Refactor | Replace a hand-made comma splitter that breaks on `"Smith, Jr."` with `csv` | 40 min |
| 30 | `030-boss-the-stats-oracle` | **Boss:** statistics for every metric | 21–29 | Extend | Given entries, report totals, averages, best day, streaks and goal days (a mini `store.overview`) | 75 min |

## Unit 4: Storing data with SQLite (31–40)

Kiro keeps everything in one SQLite file. You learn SQL step by step, the
safe way to run it from Python, and how to upgrade a database without
losing data. The boss is a mini `store.py`.

| # | Folder | New concept | Reuses | Type | The fun build | Time |
|---|--------|-------------|--------|------|---------------|------|
| 31 | `031-first-day-at-sqlite-school` | SQLite: `CREATE TABLE`, `INSERT`, `SELECT` from Python | 14, 24 | Build | A school register: enroll students and list them from a real database file | 45 min |
| 32 | `032-little-bobby-tables-returns` | Parameterized queries (`?`): stopping SQL injection | 27, 31 | Debug (2 bugs) | A guestbook a sneaky name can break. Find the 2 unsafe queries | 45 min |
| 33 | `033-page-turner-pagination` | `WHERE`, `ORDER BY`, `LIMIT` / `OFFSET` | 16, 31 | Extend | A library catalog; add filters and "next page" | 45 min |
| 34 | `034-group-hug-by` | Aggregates and `GROUP BY` (`COUNT`, `SUM`, `MIN`, `MAX`) | 22, 31, 33 | Build | Club totals: entries per member, first and last visits, all in SQL | 50 min |
| 35 | `035-the-one-and-only-upsert` | `UNIQUE` constraints and upserts (`ON CONFLICT DO UPDATE`) | 13, 32 | Extend | A trophy shelf with one trophy per day; add "add to today's count" | 50 min |
| 36 | `036-all-or-nothing-bank` | Transactions and a commit-or-rollback context manager | 13, 14, 35 | Debug (2 bugs) | A piggy bank that leaves money half-moved after an error | 50 min |
| 37 | `037-schema-renovation-crew` | Migrations: `ALTER TABLE ADD COLUMN`, `PRAGMA table_info` | 31, 36 | Build | Upgrade an old database to a new layout without losing a single row | 55 min |
| 38 | `038-json-in-a-jar-column` | JSON stored in a text column (settings with defaults) | 18, 31, 37 | Refactor | Replace six messy settings columns with one tidy JSON column | 50 min |
| 39 | `039-index-card-speedrun` | Indexes, `EXPLAIN QUERY PLAN` and partial unique indexes | 33, 35 | Extend | Make a 100,000-row query fast, and block duplicate imports with an index | 50 min |
| 40 | `040-boss-the-storage-engine` | **Boss:** the storage layer | 31–39 | Build | Metrics and entries tables, quick logging (add/set), paging, upgrades (a mini `db.py` + `store.py`) | 90 min |

## Unit 5: The web backend (41–50)

How browsers and servers talk. You build a JSON API with Python's built-in
`http.server` (exactly as Kiro does) and lock it down. The boss is a mini
`backend/api.py`.

| # | Folder | New concept | Reuses | Type | The fun build | Time |
|---|--------|-------------|--------|------|---------------|------|
| 41 | `041-hello-http-lighthouse` | HTTP and `http.server`: serving a page | 12, 14 | Build | A lighthouse web page served from your own computer | 45 min |
| 42 | `042-json-postal-service` | Request handlers and JSON responses (`do_GET`, status, headers) | 18, 24, 41 | Extend | A post office answering `/api/stamps` with JSON; add `/api/stamps/count` | 50 min |
| 43 | `043-query-string-quest` | URLs and query strings (`urllib.parse`) | 27, 42 | Build | `/api/treasure?island=skull&max=3` returns the right loot | 50 min |
| 44 | `044-the-misrouted-mail` | Routing with a decorator and regex patterns | 22, 27, 43 | Debug (2 bugs) | A router that sends `/api/entries/7` to the wrong handler | 55 min |
| 45 | `045-post-office-parcels` | Reading request bodies (POST, PUT, `Content-Length`, JSON) | 13, 42, 44 | Extend | Accept parcels by POST; add PUT to update one | 55 min |
| 46 | `046-status-code-traffic-lights` | Mapping errors to status codes (400, 404, 409, 500) | 13, 35, 45 | Refactor | Untangle copy-pasted error handling into one clean exception-to-status mapping | 55 min |
| 47 | `047-the-sloppy-bouncer` | Validating and cleaning input | 27, 28, 46 | Debug (3 bugs) | A club bouncer whose checks let bad dates, colors and names in | 55 min |
| 48 | `048-locks-on-localhost` | Web security basics: localhost binding, `Host` check, custom header against cross-site requests | 42, 45, 47 | Extend | Add the three locks Kiro uses to an unlocked API | 60 min |
| 49 | `049-the-escape-through-dot-dot` | Safe static file serving (path traversal, content types) | 14, 41, 48 | Debug (2 bugs) | A file server that leaks files through `../`; patch the holes | 55 min |
| 50 | `050-boss-the-kiro-api` | **Boss:** a JSON API over SQLite | 41–49 + 40 | Build | `/api/trackers` and `/api/entries` with GET, POST, PUT and DELETE, validation and security (a mini `api.py`), with API tests | 100 min |

## Unit 6: Browser foundations (51–60)

HTML, CSS and plain JavaScript, the layer Vue sits on. The boss is the
row of colored quick-log boxes from Kiro's original top bar, talking to a
real server.

| # | Folder | New concept | Reuses | Type | The fun build | Time |
|---|--------|-------------|--------|------|---------------|------|
| 51 | `051-html-house-party` | HTML document structure and semantic elements | 41 | Build | An invitation page with header, nav, main and footer | 40 min |
| 52 | `052-css-paint-shop` | CSS selectors, the box model and custom properties | 51 | Extend | Paint the party page with design tokens; add a dark theme | 45 min |
| 53 | `053-flexbox-and-grid-garden` | Layout with flexbox and CSS grid | 51, 52 | Build | Plant a responsive garden of cards with `grid` and `flex` | 50 min |
| 54 | `054-javascript-first-steps` | JavaScript basics (`let`/`const`, functions, arrow functions), checked with `node --test` | 3, 9 (same ideas, new language) | Build | Port Hammy's water math to JavaScript | 40 min |
| 55 | `055-map-filter-reduce-farm` | Arrays and objects: `map`, `filter`, `reduce`, `find` | 15, 22, 54 | Extend | Count the farm's eggs per hen; add "best hen of the week" | 45 min |
| 56 | `056-module-moving-vans` | ES modules (`import` / `export`) | 12, 54, 55 | Refactor | Split a one-file script into modules, the way `web/js/` is organized | 45 min |
| 57 | `057-click-the-cookie-dom` | The DOM and events (`querySelector`, `addEventListener`) | 51, 54, 56 | Build | A cookie clicker; also installs the browser test tool | 55 min |
| 58 | `058-the-fetch-that-never-came-back` | `fetch`, promises, `async` / `await` | 42, 45, 57 | Debug (3 bugs) | A weather widget that forgets to `await`, ignores errors and reads the wrong field | 60 min |
| 59 | `059-midnight-date-mixup` | Dates in JavaScript (local versus UTC, ISO strings) | 17, 54, 58 | Debug (3 bugs) | A diary app that files late-night entries under the wrong day | 60 min |
| 60 | `060-boss-quick-log-boxes` | **Boss:** quick-log boxes in plain JavaScript | 51–59 + 50 | Build | A row of metric-colored boxes with icons that log today with one click, tested in a browser (Kiro's original top row) | 100 min |

## Unit 7: Vue 3 with the full toolchain (61–70)

Real-world Vue: a project made with `npm` and Vite, single-file components
(`.vue` files), the Composition API (`<script setup>`), Pinia for shared
state, Vue Router for pages, Vue DevTools for inspecting the app, and
Vitest with Vue Test Utils for tests. The boss is Kiro's Today page, built
into a production bundle.

Kiro itself loads one vendored Vue file and writes each component as a
JavaScript object with a template string. Each handout has a "How Kiro does
it" box showing the same idea in Kiro's style, so you can read both.

| # | Folder | New concept | Reuses | Type | The fun build | Time |
|---|--------|-------------|--------|------|---------------|------|
| 61 | `061-vite-launch-pad` | A Vue project with npm and Vite: `package.json`, `npm install`, `npm run dev`, a first `.vue` single-file component | 56, 57 | Build | Launch a rocket countdown page from your first `.vue` file, with hot reload as you edit | 60 min |
| 62 | `062-directive-dance-floor` | Template syntax: `{{ }}`, `v-if`, `v-for` with `:key`, `:class`, `:style` | 55, 61 | Extend | A dance floor of colored tiles; add "spotlight" on the top dancer | 55 min |
| 63 | `063-ref-and-v-model-pet-shop` | The Composition API: `<script setup>`, `ref`, `reactive`, `@click` and `v-model` | 61, 62 | Build | A pet-adoption form with a live preview card | 60 min |
| 64 | `064-the-computed-that-forgot` | `computed` and `watch`, and inspecting state with Vue DevTools | 22, 62, 63 | Debug (3 bugs) | A shopping cart whose total goes stale and whose watcher loops; DevTools helps you catch them | 65 min |
| 65 | `065-component-lego-set` | Components and props (`defineProps`), tested with Vitest and Vue Test Utils | 24, 62, 63 | Build | Snap together `BrickBadge.vue` and `BrickCard.vue`, then mount them in tests | 65 min |
| 66 | `066-emit-the-signal-flare` | Child-to-parent events (`defineEmits`) and `v-model` on components (`defineModel`) | 63, 65 | Extend | A rescue team where each scout fires a flare; add "cancel flare" | 60 min |
| 67 | `067-slot-machine-modal` | Slots (default and named) and `<Teleport>` | 65, 66 | Refactor | Collapse three copy-pasted popups into one `ModalWindow.vue` with slots (like Kiro's `Modal.js`) | 60 min |
| 68 | `068-the-pinia-that-didnt-share` | Shared state with Pinia (`defineStore`, state, getters, actions) | 64, 65, 66 | Debug (3 bugs) | Two widgets that should share one store but drift apart (Kiro's `store.js`, the Pinia way) | 70 min |
| 69 | `069-vue-router-railway` | Vue Router: routes, `<RouterLink>`, `<RouterView>`, route params, navigation | 43, 65, 68 | Extend | A railway with stations at `/north` and `/south/:platform`; add a new line and a 404 station | 65 min |
| 70 | `070-boss-the-today-page` | **Boss:** Kiro's Today page, built for production (`npm run build`, Vite's dev proxy to a Python API) | 61–69 | Build | Cards per metric (Mark done, a +/− counter, a number box), date arrows and a day popup, talking to a small Python API | 120 min |

## Unit 8: Visualization and user experience (71–80)

What makes Kiro pleasant: calendar heatmaps, color, tooltips, undo,
accessibility and responsive layout. Everything is built as `.vue`
components in a Vite project, and you learn to package reusable behavior as
composables (`useSomething()` functions). The boss is the Insights heatmap.

| # | Folder | New concept | Reuses | Type | The fun build | Time |
|---|--------|-------------|--------|------|---------------|------|
| 71 | `071-calendar-quilt` | Calendar math: laying a year out as week columns | 53, 59, 62 | Build | Stitch a year-long quilt: one square per day, weeks as columns, month labels | 70 min |
| 72 | `072-heat-paint-levels` | Color scales with CSS variables and alpha (`rgb(var(--rgb) / 52%)`) | 26, 52, 71 | Extend | Paint the quilt by heat level; add a Less → More legend | 65 min |
| 73 | `073-month-grid-mishaps` | Month calendars with values in cells | 59, 71, 72 | Debug (3 bugs) | A month grid that starts on the wrong weekday and hides zero values | 70 min |
| 74 | `074-the-tooltip-that-wouldnt-leave` | Lifecycle hooks and cleanup (`onMounted`, `onUnmounted`) with event delegation | 57, 68, 73 | Debug (3 bugs) | One tooltip for a whole page that gets stuck, flickers and leaks listeners (Kiro's real bug!) | 70 min |
| 75 | `075-toast-with-undo-butter` | Composables: reusable logic in a `useToast()` function (timers, undo callbacks) | 66, 68 | Build | Toast messages that pop up, fade away and can undo the last action | 70 min |
| 76 | `076-keyboard-only-quest` | Accessibility: labels, `aria-pressed`, focus, keyboard use | 62, 63, 75 | Refactor | Make a mouse-only game playable by keyboard and screen reader, with nothing else changed | 75 min |
| 77 | `077-shrink-ray-responsive` | Responsive design with media queries | 53, 76 | Extend | Shrink a dashboard for phones: the sidebar becomes a bottom bar | 65 min |
| 78 | `078-contrast-detective` | Color contrast (relative luminance, WCAG ratios) | 55, 72 | Build | A detective that flags unreadable text and color pairs | 70 min |
| 79 | `079-remember-me-locker` | `localStorage` for preferences, wrapped in a `useStoredSetting()` composable | 63, 69, 75, 77 | Extend | A theme and layout locker that survives reloads; add "reset to defaults" | 60 min |
| 80 | `080-boss-the-insights-heatmap` | **Boss:** the Insights heatmap | 71–79 | Build | A year heatmap per metric with legend, tooltips, stats tiles, a show-numbers toggle, and click-a-day | 120 min |

## Unit 9: Imports, integrations and running for real (81–90)

Bringing outside data in (CSV, GPX, ZIP, web APIs, OAuth), then the
operations side: git, ports and services. The boss is Kiro's import wizard.

| # | Folder | New concept | Reuses | Type | The fun build | Time |
|---|--------|-------------|--------|------|---------------|------|
| 81 | `081-csv-column-detective` | Detecting file formats and guessing columns | 27, 28, 29 | Build | Sniff out which column is the date, which is the value, and which app wrote the file | 75 min |
| 82 | `082-gpx-trail-tracker` | Parsing XML (`ElementTree`, namespaces) | 17, 24, 81 | Extend | Read a hike from GPX; add total distance and elevation (the distance formula is given) | 75 min |
| 83 | `083-the-zip-file-zombies` | ZIP archives (`zipfile`, in-memory files, size limits) | 13, 14, 82 | Debug (3 bugs) | An unzipper that misses nested folders and can be flooded by a zip bomb | 75 min |
| 84 | `084-import-without-duplicates` | Idempotent imports (preview, map, upsert by external ID) | 35, 39, 81 | Build | Importing the same export twice must update, never duplicate | 90 min |
| 85 | `085-api-postcard-client` | Calling a web API (`urllib.request`, paging, errors, 429) | 42, 58, 84 | Extend | Fetch postcards page by page from a local fake API; add "only new since last sync" | 80 min |
| 86 | `086-oauth-key-cutter` | OAuth 2: authorization code flow and token refresh | 43, 48, 85 | Debug (4 bugs) | Connect to a fake service; its tokens never refresh and secrets leak | 90 min |
| 87 | `087-git-time-machine` | Git: commits, branches, diffs, `.gitignore` | 14, 20 | Build | Travel through a project's history; keep the database out of git | 60 min |
| 88 | `088-port-patrol` | Processes, ports and signals on Linux (`/proc/net/tcp`, SIGTERM) | 13, 19, 27 | Extend | List who's listening on which port; add "stop the program on port N" | 80 min |
| 89 | `089-the-space-in-the-path` | systemd unit files and quoting | 3, 19, 88 | Debug (3 bugs) | A service generator that breaks on folders like `kiro + claude` (Kiro's real bug!) | 75 min |
| 90 | `090-boss-the-import-wizard` | **Boss:** upload, preview, map, import | 81–89 | Build | Drop a CSV, GPX or ZIP; preview activities; choose metrics; import into SQLite without duplicates | 120 min |

## Unit 10: Rebuild mini-Kiro, then level it up (91–100)

You rebuild a simplified Kiro from the pieces you've learned, then give it
what the real one lacks: tests, logging, security, speed and backups.
Each assignment ships the finished mini-Kiro from the step before as its
starter, so every folder still stands alone.

| # | Folder | New concept | Reuses | Type | The fun build | Time |
|---|--------|-------------|--------|------|---------------|------|
| 91 | `091-mini-kiro-foundations` | Wiring a full-stack app: a Python API, SQLite, and a Vite + Vue frontend (dev proxy in development, Python serving the built `dist/` in production) | 40, 50, 70 | Build | The skeleton: `server.py`, `db.py`, `store.py` and a Vue app with Router and Pinia, running together | 120 min |
| 92 | `092-mini-kiro-metrics` | End-to-end feature work (an API route plus a page plus tests) | 50, 65, 67, 91 | Extend | Add the Metrics page: create, edit and reorder metrics through the API | 110 min |
| 93 | `093-mini-kiro-today` | Optimistic UI updates in Pinia actions, rolled back if the server says no | 70, 75, 92 | Extend | Add the Today page: quick logging with undo, a Cards/Cells switch | 120 min |
| 94 | `094-mini-kiro-insights-bug-hunt` | Debugging across layers (SQL to API to UI) | 23, 59, 80, 93 | Debug (4 bugs) | Insights is wired in, but streaks, dates and levels are subtly wrong | 110 min |
| 95 | `095-mini-kiro-test-fortress` | **Level-up:** a full test suite (`unittest`, Vitest, Playwright) with ESLint, and CI | 21, 50, 60, 65, 94 | Build | Write the test suite mini-Kiro never had, add linting, and run it all in a GitHub Actions workflow | 120 min |
| 96 | `096-mini-kiro-log-and-learn` | **Level-up:** `logging` and schema versioning (`PRAGMA user_version`) | 37, 46, 95 | Refactor | Swap `print` for real logging and column checks for version numbers; every test still passes | 100 min |
| 97 | `097-mini-kiro-shields-up` | **Level-up:** security headers, body size limits, rate limiting | 48, 49, 96 | Extend | Raise the shields: CSP, `nosniff`, request limits, and tests that prove them | 100 min |
| 98 | `098-mini-kiro-speed-run` | **Level-up:** measuring and fixing performance (`timeit`, N+1 queries, lazy-loaded routes) | 34, 39, 69, 97 | Refactor | Turn Today's one-query-per-metric (N+1) into one grouped query, split the bundle per page, measure both, and prove nothing changed | 110 min |
| 99 | `099-mini-kiro-safety-net` | **Level-up:** backups and restore (`sqlite3` backup API, scheduled export) | 36, 87, 89, 98 | Extend | Nightly backups with a systemd timer, keeping 7 old copies, and a tested restore | 110 min |
| 100 | `100-boss-mini-kiro-launch-day` | **Final boss:** ship it | everything | Build | Assemble the polished mini-Kiro: all features and level-ups, passing an accessibility audit and the whole test suite | 120 min |

---

## Type sequence check

After unit 1, no type appears more than twice in a row.

```
 1-10  B B B E B B B D B B
11-20  E R E B R E B D B B
21-30  E E D B R E B D R E
31-40  B D E B E D B R E B
41-50  B E B D E R D E D B
51-60  B E B B E R B D D B
61-70  B E B D B E R D E B
71-80  B E D D B R E B E B
81-90  B E D B E D B E D B
91-100 B E E D B R E R E B
```

Totals: Build 39, Extend 27, Debug 19, Refactor 15.

Debug bug counts grow from 1 obvious bug (8, 18) to 2 (23, 28, 32, 36, 44,
49), 3 (47, 58, 59, 64, 68, 73, 74, 83, 89) and 4 subtle ones (86, 94).
