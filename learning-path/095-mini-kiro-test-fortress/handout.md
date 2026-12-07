# 095 · mini-Kiro Test Fortress

**Unit 10: Rebuild mini-Kiro, then level it up** · Assignment 95 of 100 · Type: **Build** · Time: about 120 minutes

## Mission

mini-Kiro has a handful of tests, written whenever a bug bit. Build it a
**fortress**: an API test suite against a real server, Vitest tests for
the logic and a component, a browser test that clicks through the real
app, a linter, and a CI workflow that runs it all on every push. Then
prove the fortress works: the checks will **plant bugs** in a copy of
your project, and your tests have to catch them.

## What you'll learn

- Three kinds of test and what each is good for: **unit** (one function),
  **component / API** (one piece, with its neighbours faked or real),
  **end-to-end** (the whole app in a real browser).
- Testing an HTTP server for real: a spare port, a fresh database per test.
- Testing a Pinia store and a component with Vitest and Vue Test Utils.
- End-to-end tests with **Playwright for Python**.
- **ESLint** with the Vue plugin, and a **GitHub Actions** workflow.
- **Mutation testing**: judging tests by the bugs they catch.

## Why it matters

Kiro itself has no automated tests yet: every change to `backend/` and
`web/` is checked by hand, in the browser. That's fine for one person's
small app and risky for anything bigger, and mini-Kiro is where you can
do better. A test suite is only worth something if it fails when the
code is wrong. "95% coverage" can still miss the bug that matters; a
planted bug can't hide.

## The concept

**The test pyramid.** Many small, fast tests at the bottom; a few slow,
realistic ones at the top:

```text
           e2e        2-5 tests   a browser, the built app, the real server
       component/API  10-20       one store, one component, one route
          unit        lots        one function: shownValue, yearStats, store.log
```

**A real server in a test.** Port `0` asks the system for any free port,
and a temporary database keeps each test on its own:

```python
# A different server, the same idea.
self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), recipes.Handler)
threading.Thread(target=self.httpd.serve_forever, args=(0.05,), daemon=True).start()
port = self.httpd.server_address[1]
# ... and in tearDown: self.httpd.shutdown(); self.httpd.server_close()
```

**Faking `fetch`** lets a store test choose the server's answer:

```javascript
globalThis.fetch = vi.fn(async () => new Response(JSON.stringify({ error: "no" }), { status: 500 }));
```

**Mutation testing.** Change one thing in the code (`SUM` to `MAX`, `404`
to `400`) and run the tests. If they still pass, nothing tests that
line. The checks do this eight times.

## Your tasks

Work in `starter/` (mini-Kiro as it was after 94).

1. **ESLint.** Install it:
   `npm install -D eslint@10.16.0 eslint-plugin-vue@10.13.0 @eslint/js@10.0.1 globals@17.15.0`.
   Write `eslint.config.js` (flat config): `js.configs.recommended`,
   `...pluginVue.configs["flat/essential"]`, browser and node globals,
   and ignore `dist/`. Add `"lint": "eslint ."` to `package.json` and fix
   what it finds (there's one real problem in the code).
2. **`tests/test_server.py`**: a real server per test (above) and at least
   6 tests: creating and listing, logging adds up, changes without
   `X-Kiro: 1` get `403` and change nothing, another `Host` gets `403`, an
   unknown metric gets `404`, bad input gets `400`. With the tests from
   92 and 94 that makes at least 10.
3. **Vitest tests in `src/__tests__/`** (at least 12 in all, with 94's):
   - `format.test.js`: `shownValue` for every kind, with and without a value;
   - `stats.test.js`: `yearStats`, including a streak across the end of a month;
   - `day.test.js`: the day store with a fake `fetch`: success, the guess
     before the answer, rollback, undo;
   - `MetricCard.test.js`: `mount()` it and check what it emits for each kind.
4. **`e2e/test_today.py`**: Playwright for Python
   (`pip install playwright==1.63.0`, then `python3 -m playwright install chromium`).
   Start `server.py` on a free port with a temporary `--db`, then at least
   2 tests: create Water through the API, click **+1** on the page, see
   `1`, reload, still `1`; and the nav reaches every page. Skip the tests
   (`unittest.SkipTest`) if there's no `dist/`. Add
   `"e2e": "python3 -m unittest discover -s e2e -v"` to `package.json`.
5. **`.github/workflows/ci.yml`**: on `push` and `pull_request`, set up
   Python and Node, then run: the Python tests, `npm ci`, `npm run lint`,
   `npm run test:mine`, `npm run build`, and (after installing Playwright)
   `npm run e2e`. Commit `package-lock.json`: `npm ci` needs it.

## Done when

All 16 cases in `examples/EXAMPLES.md` pass. Three of them:

| Case | Result |
|------|--------|
| plant "no rollback" | `{"caught": true}`: a test of yours fails |
| plant "the page never loads" | `{"caught": true}`: only the e2e tests can see this |
| lint a file with a `v-for` and no `:key` | fails with `vue/require-v-for-key` |

```bash
python3 -m unittest discover -s tests -v      # a few minutes: it runs your suites many times
```

## Stretch goal

Push to GitHub and watch the workflow run on the **Actions** tab. Then
add a status badge to a README, and make the workflow upload Playwright's
screenshots when the e2e step fails (`actions/upload-artifact`, with
`if: failure()`).

## Reflect

- Which planted bug did your first attempt miss? What was the test you
  added, and which layer of the pyramid is it in?
- Why does the "page never loads" bug get past every unit test?
- What's the cost of moving a check *up* the pyramid?

## Hints

<details><summary>Hint 1</summary>

`server.DB_PATH` is a module variable: set it in `setUp` to a file in a
`tempfile.TemporaryDirectory()` and put the old value back in `tearDown`.
Use `http.client.HTTPConnection("localhost", port)` and pass your own
`Host` header to test the localhost check.

</details>

<details><summary>Hint 2</summary>

In a store test: `setActivePinia(createPinia())` in `beforeEach`, set
`store.date` and `store.metrics` by hand, and keep the real `fetch` in a
variable to put back in `afterEach`. For "the guess before the answer",
call `store.log(...)` *without* `await`, check, then `await` it.

</details>

<details><summary>Hint 3</summary>

ESLint's complaint is in `MetricCard.vue`: `const props = defineProps(...)`
where `props` is never used. The template can read props without it:
`defineProps({...})` on its own is enough.

</details>
