# Kiro learning path

100 small, hands-on assignments that take you from your first Python
program to rebuilding a simplified Kiro, **mini-Kiro**, and then making
it better than the original: tests at every level, linting and CI,
migrations, security headers, speed, backups and an accessibility audit.

Each assignment teaches one new concept through a small, playful build,
and reuses earlier ones so they stick. Every tenth assignment is a
**boss** that combines its unit into a mini version of a real Kiro
feature. Every handout points at the part of Kiro that uses what you're
learning, so you can read real code alongside.

- `SKILL_MAP.md`: what Kiro is made of, and the skills it takes.
- `CURRICULUM.md`: the plan: units, concepts, what each assignment reuses.
- `PROGRESS.md`: how the course was built, and why it's built that way.

## How each assignment works

Every assignment is a folder, `NNN-name/`:

| Inside | What it is |
|--------|------------|
| `handout.md` and `NNN-name.pdf` | The brief: Mission, What you'll learn, Why it matters (with a Kiro file to read), The concept (a worked example that isn't the answer), Your tasks, Done when, a Stretch goal, Reflect, and up to three Hints, hidden at the end. |
| `starter/` | Where you work. It runs as it is; your job is to finish it. |
| `examples/` | `EXAMPLES.md`, the cases to read (normal, edge and invalid inputs, each with the exact expected result), and `cases.json`, the same cases for the checks. |
| `tests/` | The checks, and sometimes `CHECKLIST.md` for what only a person can judge. |

The four **types**:

- **Build**: stubs and TODOs; you write the code.
- **Extend**: working code; you add a feature.
- **Debug**: code with a stated number of planted bugs (one obvious one at
  first, four subtle ones by assignment 94). Find them, fix them, say what
  each one was.
- **Refactor**: working but messy code. The checks pass before you start,
  and must still pass when you finish; a checklist covers the improvement.

Work through them in order. Each folder stands alone, so you can always
go back to one, but later ones assume the earlier concepts.

## Setting up

You need, in this order:

| Tool | Needed from | How |
|------|-------------|-----|
| Python 3.11 or newer | assignment 1 | [python.org](https://www.python.org/downloads/) (assignment 1 walks you through it) |
| A code editor | assignment 1 | VS Code works well |
| Node.js 20.19 or newer | assignment 51 (unit 6) | [nodejs.org](https://nodejs.org/) |
| Playwright for Python | assignment 57 | `python3 -m pip install playwright==1.63.0`, then `python3 -m playwright install chromium` |
| npm packages | assignment 61 (unit 7) onward | `npm install` in each `starter/` (exact versions are in its `package.json`) |
| git | assignment 87 | [git-scm.com](https://git-scm.com/) |
| PyYAML | assignment 95 | `python3 -m pip install pyyaml` (the checks read your CI workflow with it) |
| Linux with systemd (optional) | 89 and 99 | only to try the services and timers for real; the checks don't need it |

Everything else is built in: the Python checks use `unittest`, unit 6
uses `node --test`, and units 7 to 10 use Vitest with Vue Test Utils.

## Running the checks

Always from the **assignment folder** (the one with `handout.md`), not
from `starter/`:

| Assignments | Command |
|-------------|---------|
| Python (units 1 to 5 and 9), pages in a browser (some of unit 6), and the API side of unit 10 | `python3 -m unittest discover -s tests -v` |
| Plain JavaScript (unit 6) | `node --test tests/` |
| Vue (units 7 and 8, and the pages of unit 10) | `cd starter`, `npm install` once, then `npm test` |

Each handout's **Done when** section gives the exact command. Unit 10
assignments have both kinds of case: run both commands. A failing check
prints the case's name; look it up in `examples/EXAMPLES.md` to see what
was sent and what was expected.

In unit 10 you also write your own tests inside mini-Kiro
(`starter/tests/`, `starter/src/__tests__/`, `starter/e2e/`). Assignment
95's checks run them, and plant bugs to see whether they catch them.

## Solutions

`_solutions/NNN-name/` holds a working solution for every assignment.
Try first; look only when you're stuck, after the hints. Debug
assignments also have `BUGS.md` there, saying where each bug was, what it
did, and the fix. `cases_spec.json` in each is the hand-written input the
examples are generated from.

To run an assignment's checks against its solution:

```bash
KIRO_LP_TARGET=../_solutions/NNN-name python3 -m unittest discover -s tests -v
```

## For course authors

| Script | What it does |
|--------|--------------|
| `python3 scripts/make_examples.py NNN` | Runs `cases_spec.json` against the solution and writes `examples/cases.json` and `EXAMPLES.md`: expected results always come from running the solution, never typed by hand. |
| `scripts/build_pdfs [N ...]` | Turns handouts into PDFs (needs `pandoc` and Chrome or Chromium). |
| `python3 scripts/verify.py N [M] \| all` | Checks an assignment is complete: every handout section, an up-to-date PDF, at least 10 cases, the checks **failing** on the starter (Refactor: passing) and **passing** on the solution. |

`scripts/templates/` holds the shared test harnesses copied into each
`tests/` folder.

## All 100 assignments

About 102 hours in total; times are estimates for a beginner.

| # | Assignment | New concept | Type | Time |
|---|------------|-------------|------|------|
| 1 | [Hello, Habit Hamster](001-hello-habit-hamster/) | Running a Python program and changing one line (`print`) | Build | 20 min |
| 2 | [Water Bottle Math](002-water-bottle-math/) | Variables and arithmetic (`+ - * /`, `//`, `%`) | Build | 20 min |
| 3 | [Name Tag Nebula](003-name-tag-nebula/) | Strings and f-strings (formatting numbers) | Build | 25 min |
| 4 | [Goalie of Good Habits](004-goalie-of-good-habits/) | `if` / `elif` / `else` and comparisons | Extend | 25 min |
| 5 | [Ask the Oracle Owl](005-ask-the-oracle-owl/) | Reading input with `input()` and converting types (`int`, `float`) | Build | 30 min |
| 6 | [Snack Stack](006-snack-stack-lists/) | Lists: creating, indexing, `append`, `len` | Build | 30 min |
| 7 | [Loop-de-Loop Bakery](007-loop-de-loop-bakery/) | `for` loops and adding up (accumulators) | Build | 30 min |
| 8 | [The Dictionary of Moods](008-the-dictionary-of-moods/) | Dictionaries: keys, values, lookups, `.get` | Debug | 30 min |
| 9 | [Function Junction Diner](009-function-junction-diner/) | Functions: parameters, `return`, calling | Build | 35 min |
| 10 | [BOSS: Habit Hamster HQ](010-boss-habit-hamster-hq/) | Boss: a quick-log program for several metrics | Build | 45 min |
| 11 | [While the Kettle Boils](011-while-the-kettle-boils/) | `while` loops, `break` and `continue` | Extend | 30 min |
| 12 | [Modules Moving Day](012-modules-moving-day/) | Modules and `import` (`if __name__ == "__main__"`) | Refactor | 35 min |
| 13 | [Exception Expedition](013-exception-expedition/) | Exceptions: `try` / `except` / `raise` | Extend | 35 min |
| 14 | [The Diary in the Drawer](014-the-diary-in-the-drawer/) | Reading and writing text files with `pathlib` and `with` | Build | 35 min |
| 15 | [Comprehension Compression Co.](015-comprehension-compression-co/) | List and dict comprehensions | Refactor | 35 min |
| 16 | [The Sorting Hat for Snacks](016-sorting-hat-for-snacks/) | Sorting with `sorted`, `key=` and `lambda` | Extend | 35 min |
| 17 | [The Calendar Time Machine](017-calendar-time-machine/) | Dates: `date`, `timedelta`, ISO strings (`YYYY-MM-DD`) | Build | 40 min |
| 18 | [The JSON Jar of Secrets](018-json-jar-of-secrets/) | JSON: `json.dumps` / `json.loads`, saving data | Debug | 35 min |
| 19 | [The Command-Line Kitchen](019-command-line-kitchen/) | `argparse`: arguments, options and subcommands | Build | 40 min |
| 20 | [BOSS: The Pocket Tracker](020-boss-the-pocket-tracker/) | Boss: a file-backed tracker command | Build | 60 min |
| 21 | [Test Pilot Academy](021-test-pilot-academy/) | Writing tests with `unittest` (`assertEqual`, `assertRaises`) | Extend | 40 min |
| 22 | [The Function Vending Machine](022-function-vending-machine/) | Functions as values (a dict of functions) | Extend | 40 min |
| 23 | [The Case of the Broken Streak](023-the-case-of-the-broken-streak/) | Algorithms over dates (walking back day by day) | Debug | 45 min |
| 24 | [Class Act Metrics](024-class-act-metrics/) | Classes: `__init__`, attributes, methods | Build | 45 min |
| 25 | [Sock Drawer Sorting](025-sock-drawer-sorting/) | Grouping with `dict.setdefault` / `defaultdict` | Refactor | 40 min |
| 26 | [The Thermometer of Effort](026-thermometer-of-effort/) | Scaling numbers into levels (clamping, percentiles) | Extend | 45 min |
| 27 | [Regex Rodeo](027-regex-rodeo/) | Regular expressions (`re.fullmatch`, groups) | Build | 45 min |
| 28 | [The Date That Wasn't](028-the-date-that-wasnt/) | Parsing dates in many formats (`strptime`, trying formats in turn) | Debug | 45 min |
| 29 | [Comma Chaos Cleanup](029-comma-chaos-cleanup/) | The `csv` module (reading and writing) | Refactor | 40 min |
| 30 | [BOSS: The Stats Oracle](030-boss-the-stats-oracle/) | Boss: statistics for every metric | Extend | 75 min |
| 31 | [First Day at SQLite School](031-first-day-at-sqlite-school/) | SQLite: `CREATE TABLE`, `INSERT`, `SELECT` from Python | Build | 45 min |
| 32 | [Little Bobby Tables Returns](032-little-bobby-tables-returns/) | Parameterized queries (`?`): stopping SQL injection | Debug | 45 min |
| 33 | [Page Turner](033-page-turner-pagination/) | `WHERE`, `ORDER BY`, `LIMIT` / `OFFSET` | Extend | 45 min |
| 34 | [Group Hug By](034-group-hug-by/) | Aggregates and `GROUP BY` (`COUNT`, `SUM`, `MIN`, `MAX`) | Build | 50 min |
| 35 | [The One and Only Upsert](035-the-one-and-only-upsert/) | `UNIQUE` constraints and upserts (`ON CONFLICT DO UPDATE`) | Extend | 50 min |
| 36 | [All or Nothing Bank](036-all-or-nothing-bank/) | Transactions and a commit-or-rollback context manager | Debug | 50 min |
| 37 | [Schema Renovation Crew](037-schema-renovation-crew/) | Migrations: `ALTER TABLE ADD COLUMN`, `PRAGMA table_info` | Build | 55 min |
| 38 | [JSON in a Jar Column](038-json-in-a-jar-column/) | JSON stored in a text column (settings with defaults) | Refactor | 50 min |
| 39 | [Index Card Speedrun](039-index-card-speedrun/) | Indexes, `EXPLAIN QUERY PLAN` and partial unique indexes | Extend | 50 min |
| 40 | [Boss: The Storage Engine](040-boss-the-storage-engine/) | Boss: the storage layer | Build | 90 min |
| 41 | [Hello HTTP Lighthouse](041-hello-http-lighthouse/) | HTTP and `http.server`: serving a page | Build | 45 min |
| 42 | [JSON Postal Service](042-json-postal-service/) | Request handlers and JSON responses (`do_GET`, status, headers) | Extend | 50 min |
| 43 | [Query String Quest](043-query-string-quest/) | URLs and query strings (`urllib.parse`) | Build | 50 min |
| 44 | [The Misrouted Mail](044-the-misrouted-mail/) | Routing with a decorator and regex patterns | Debug | 55 min |
| 45 | [Post Office Parcels](045-post-office-parcels/) | Reading request bodies (POST, PUT, `Content-Length`, JSON) | Extend | 55 min |
| 46 | [Status Code Traffic Lights](046-status-code-traffic-lights/) | Mapping errors to status codes (400, 404, 409, 500) | Refactor | 55 min |
| 47 | [The Sloppy Bouncer](047-the-sloppy-bouncer/) | Validating and cleaning input | Debug | 55 min |
| 48 | [Locks on Localhost](048-locks-on-localhost/) | Web security basics: localhost binding, `Host` check, custom header against cross-site requests | Extend | 60 min |
| 49 | [The Escape Through Dot-Dot](049-the-escape-through-dot-dot/) | Safe static file serving (path traversal, content types) | Debug | 55 min |
| 50 | [Boss: The Kiro API](050-boss-the-kiro-api/) | Boss: a JSON API over SQLite | Build | 100 min |
| 51 | [HTML House Party](051-html-house-party/) | HTML document structure and semantic elements | Build | 40 min |
| 52 | [CSS Paint Shop](052-css-paint-shop/) | CSS selectors, the box model and custom properties | Extend | 45 min |
| 53 | [Flexbox and Grid Garden](053-flexbox-and-grid-garden/) | Layout with flexbox and CSS grid | Build | 50 min |
| 54 | [JavaScript First Steps](054-javascript-first-steps/) | JavaScript basics (`let`/`const`, functions, arrow functions), checked with `node --test` | Build | 40 min |
| 55 | [Map, Filter, Reduce Farm](055-map-filter-reduce-farm/) | Arrays and objects: `map`, `filter`, `reduce`, `find` | Extend | 45 min |
| 56 | [Module Moving Vans](056-module-moving-vans/) | ES modules (`import` / `export`) | Refactor | 45 min |
| 57 | [Click the Cookie](057-click-the-cookie-dom/) | The DOM and events (`querySelector`, `addEventListener`) | Build | 55 min |
| 58 | [The Fetch That Never Came Back](058-the-fetch-that-never-came-back/) | `fetch`, promises, `async` / `await` | Debug | 60 min |
| 59 | [Midnight Date Mixup](059-midnight-date-mixup/) | Dates in JavaScript (local versus UTC, ISO strings) | Debug | 60 min |
| 60 | [Boss: Quick-Log Boxes](060-boss-quick-log-boxes/) | Boss: quick-log boxes in plain JavaScript | Build | 100 min |
| 61 | [Vite Launch Pad](061-vite-launch-pad/) | A Vue project with npm and Vite: `package.json`, `npm install`, `npm run dev`, a first `.vue` single-file component | Build | 60 min |
| 62 | [Directive Dance Floor](062-directive-dance-floor/) | Template syntax: `{{ }}`, `v-if`, `v-for` with `:key`, `:class`, `:style` | Extend | 55 min |
| 63 | [Ref and v-model Pet Shop](063-ref-and-v-model-pet-shop/) | The Composition API: `<script setup>`, `ref`, `reactive`, `@click` and `v-model` | Build | 60 min |
| 64 | [The Computed That Forgot](064-the-computed-that-forgot/) | `computed` and `watch`, and inspecting state with Vue DevTools | Debug | 65 min |
| 65 | [Component Lego Set](065-component-lego-set/) | Components and props (`defineProps`), tested with Vitest and Vue Test Utils | Build | 65 min |
| 66 | [Emit the Signal Flare](066-emit-the-signal-flare/) | Child-to-parent events (`defineEmits`) and `v-model` on components (`defineModel`) | Extend | 60 min |
| 67 | [Slot Machine Modal](067-slot-machine-modal/) | Slots (default and named) and `<Teleport>` | Refactor | 60 min |
| 68 | [The Pinia That Didn't Share](068-the-pinia-that-didnt-share/) | Shared state with Pinia (`defineStore`, state, getters, actions) | Debug | 70 min |
| 69 | [Vue Router Railway](069-vue-router-railway/) | Vue Router: routes, `<RouterLink>`, `<RouterView>`, route params, navigation | Extend | 65 min |
| 70 | [Boss: The Today Page](070-boss-the-today-page/) | Boss: Kiro's Today page, built for production (`npm run build`, Vite's dev proxy to a Python API) | Build | 120 min |
| 71 | [Calendar Quilt](071-calendar-quilt/) | Calendar math: laying a year out as week columns | Build | 70 min |
| 72 | [Heat Paint Levels](072-heat-paint-levels/) | Color scales with CSS variables and alpha (`rgb(var(--rgb) / 52%)`) | Extend | 65 min |
| 73 | [Month Grid Mishaps](073-month-grid-mishaps/) | Month calendars with values in cells | Debug | 70 min |
| 74 | [The Tooltip That Wouldn't Leave](074-the-tooltip-that-wouldnt-leave/) | Lifecycle hooks and cleanup (`onMounted`, `onUnmounted`) with event delegation | Debug | 70 min |
| 75 | [Toast with Undo Butter](075-toast-with-undo-butter/) | Composables: reusable logic in a `useToast()` function (timers, undo callbacks) | Build | 70 min |
| 76 | [Keyboard-Only Quest](076-keyboard-only-quest/) | Accessibility: labels, `aria-pressed`, focus, keyboard use | Refactor | 75 min |
| 77 | [Shrink Ray Responsive](077-shrink-ray-responsive/) | Responsive design with media queries | Extend | 65 min |
| 78 | [Contrast Detective](078-contrast-detective/) | Color contrast (relative luminance, WCAG ratios) | Build | 70 min |
| 79 | [Remember-Me Locker](079-remember-me-locker/) | `localStorage` for preferences, wrapped in a `useStoredSetting()` composable | Extend | 60 min |
| 80 | [Boss: The Insights Heatmap](080-boss-the-insights-heatmap/) | Boss: the Insights heatmap | Build | 120 min |
| 81 | [CSV Column Detective](081-csv-column-detective/) | Detecting file formats and guessing columns | Build | 75 min |
| 82 | [GPX Trail Tracker](082-gpx-trail-tracker/) | Parsing XML (`ElementTree`, namespaces) | Extend | 75 min |
| 83 | [The Zip File Zombies](083-the-zip-file-zombies/) | ZIP archives (`zipfile`, in-memory files, size limits) | Debug | 75 min |
| 84 | [Import Without Duplicates](084-import-without-duplicates/) | Idempotent imports (preview, map, upsert by external ID) | Build | 90 min |
| 85 | [API Postcard Client](085-api-postcard-client/) | Calling a web API (`urllib.request`, paging, errors, 429) | Extend | 80 min |
| 86 | [OAuth Key Cutter](086-oauth-key-cutter/) | OAuth 2: authorization code flow and token refresh | Debug | 90 min |
| 87 | [Git Time Machine](087-git-time-machine/) | Git: commits, branches, diffs, `.gitignore` | Build | 60 min |
| 88 | [Port Patrol](088-port-patrol/) | Processes, ports and signals on Linux (`/proc/net/tcp`, SIGTERM) | Extend | 80 min |
| 89 | [The Space in the Path](089-the-space-in-the-path/) | systemd unit files and quoting | Debug | 75 min |
| 90 | [Boss: The Import Wizard](090-boss-the-import-wizard/) | Boss: upload, preview, map, import | Build | 120 min |
| 91 | [mini-Kiro Foundations](091-mini-kiro-foundations/) | Wiring a full-stack app: a Python API, SQLite, and a Vite + Vue frontend (dev proxy in development, Python serving the built `dist/` in production) | Build | 120 min |
| 92 | [mini-Kiro Metrics](092-mini-kiro-metrics/) | End-to-end feature work (an API route plus a page plus tests) | Extend | 110 min |
| 93 | [mini-Kiro Today](093-mini-kiro-today/) | Optimistic UI updates in Pinia actions, rolled back if the server says no | Extend | 120 min |
| 94 | [mini-Kiro Insights Bug Hunt](094-mini-kiro-insights-bug-hunt/) | Debugging across layers (SQL to API to UI) | Debug | 110 min |
| 95 | [mini-Kiro Test Fortress](095-mini-kiro-test-fortress/) | a full test suite (`unittest`, Vitest, Playwright) with ESLint, and CI | Build | 120 min |
| 96 | [mini-Kiro Log and Learn](096-mini-kiro-log-and-learn/) | `logging` and schema versioning (`PRAGMA user_version`) | Refactor | 100 min |
| 97 | [mini-Kiro Shields Up](097-mini-kiro-shields-up/) | security headers, body size limits, rate limiting | Extend | 100 min |
| 98 | [mini-Kiro Speed Run](098-mini-kiro-speed-run/) | measuring and fixing performance (`timeit`, N+1 queries, lazy-loaded routes) | Refactor | 110 min |
| 99 | [mini-Kiro Safety Net](099-mini-kiro-safety-net/) | backups and restore (`sqlite3` backup API, scheduled export) | Extend | 110 min |
| 100 | [Boss: mini-Kiro Launch Day](100-boss-mini-kiro-launch-day/) | Final boss: ship it | Build | 120 min |

## What isn't automated, and other limits

- **Assignment 1 has no examples.** It's about installing Python and running
  a first program, so it has a `CHECKLIST.md` instead of cases.
- **Checklists.** 21 assignments have a `tests/CHECKLIST.md` for what a
  program can't judge: how a layout looks at a given width, whether a page
  works with only a keyboard or a screen reader, timings you measured,
  whether a refactor made the code clearer. Assignments 1, 12, 15, 25, 29,
  38, 46, 50, 53, 56, 61, 65, 67, 70, 72, 76, 77, 90, 96, 98 and 100.
- **The real world is faked in the checks.** Nothing touches the internet,
  your own processes or your real systemd: unit 9 uses fake APIs, a fake
  `/proc`, scripted git repositories and generated unit files. Trying the
  services and timers on a real machine (89, 99) and watching CI run on
  GitHub (95) are optional steps in the handouts.
- **Unit 10's checks are slow.** 95 runs your suites once per planted bug
  (a few minutes), and 100 builds the app and audits it in Chromium.
- **100's audit is a subset.** `tests/audit.js` checks names, `lang`, the
  title, landmarks, heading order, table captions, duplicate ids, text
  contrast and fitting a 360 px screen. It's no substitute for a full
  tool like Lighthouse or for trying the app yourself: the checklist covers
  keyboard, screen reader and zoom.
- **98's speed-up is measured, not promised.** One grouped query instead of
  one per metric is the goal; how much faster that is depends on your
  computer (on the one used to build the course: about 1.4× at 150
  metrics, 2× at 1000).
- **Where mini-Kiro and Kiro differ.** Units 7 to 10 use Vite, single-file
  components, Pinia, Vue Router and Vitest; Kiro itself uses Vue with no
  build step. Each Vue handout says how Kiro does the same thing, and the
  unit 10 handouts say plainly where mini-Kiro goes further than Kiro
  (tests, CI, migrations, security headers, rate limiting, backups).
- **Tested with** Python 3.13, Node.js 22, Playwright 1.63 and Chromium
  on Linux. The PDFs need `pandoc` and Chrome or Chromium to rebuild.
