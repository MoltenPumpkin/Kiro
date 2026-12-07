# 069 · Vue Router Railway

**Unit 7: Vue 3 with the full toolchain** · Assignment 69 of 100 · Type: **Extend** · Time: about 65 minutes

## Mission

All aboard! The Kiro railway is one app with many **stations**, and each
has its own address: `/north`, `/south/2` (platform 2). The browser's
back button works, and you can bookmark any station. Open a new line to
the east, make sure nobody waits on a platform that doesn't exist, and
build a "lost property" station for addresses that lead nowhere.

## What you'll learn

- **Vue Router**: routes, `<RouterView>` and `<RouterLink>`.
- Route **params** (`/south/:platform`) with `useRoute()`.
- Moving in code with `useRouter().push(...)`.
- A **navigation guard** (`router.beforeEach`), and a catch-all route for 404s.

## Why it matters

A single-page app swaps pages without reloading, but people still expect
the address bar to work: links, bookmarks, Back, Refresh. A router keeps
the address and the page in step. Kiro's pages (Today, Insights,
Entries...) are routes too.

> **How Kiro does it.** Kiro has a tiny hand-written router in
> `web/js/main.js`: `readHash()` reads addresses like `#/today` and picks a
> page from `PAGES`. Vue Router does the same with clean addresses
> (`/today`, no `#`), params, guards and history, and it's the standard.

## The concept

```javascript
// src/router.js
import { createRouter, createWebHistory } from "vue-router";
import HomePage from "./pages/HomePage.vue";
import BookPage from "./pages/BookPage.vue";
import LostPage from "./pages/LostPage.vue";

const routes = [
  { path: "/", component: HomePage },
  { path: "/books/:id", component: BookPage },          // :id is a param
  { path: "/old-books", redirect: "/" },
  { path: "/:pathMatch(.*)*", component: LostPage },    // anything else
];

export function createAppRouter(history = createWebHistory()) {
  return createRouter({ history, routes });
}
```

```vue
<!-- App.vue -->
<nav><RouterLink to="/">Home</RouterLink> <RouterLink to="/books/7">Book 7</RouterLink></nav>
<RouterView />      <!-- the current route's page shows here -->
```

```vue
<!-- BookPage.vue -->
<script setup>
import { useRoute, useRouter } from "vue-router";
const route = useRoute();        // route.params.id is "7" (always text)
const router = useRouter();
function next() {
  router.push(`/books/${Number(route.params.id) + 1}`);
}
</script>
```

- `<RouterLink>` makes an `<a>` that changes page without reloading. The
  link to the current page gets the class `router-link-active`.
- When only a param changes (`/books/7` to `/books/8`), Vue keeps the same
  page component and just updates `route.params`, so read it in the
  template or in a `computed`, not once at the start.
- A **guard** can stop or redirect a navigation. `router.beforeEach((to) =>
  ...)` runs before every move: return `true` to go ahead, or an address to
  go there instead. (A route can also have its own `beforeEnter` guard, but
  that one only runs when you arrive from a *different* route, not when
  just a param changes, so it can't police `/books/7` to `/books/-1`.)
- Routes are tried in order; the catch-all goes last.
- `createAppRouter(history)` lets the checks use a pretend history
  (`createMemoryHistory`) instead of the browser's address bar.

## Your tasks

The router (`src/router.js`), Home, North and South stations already work.
Extend them:

1. **The East line.** Add `/east` (`EastLine.vue`: one
   `<RouterLink class="stop-link">` per stop in `EAST_STOPS` from
   `src/stations.js`, to `/east/STOP`) and `/east/:stop` (`EastStop.vue`:
   `<h2>Welcome to STOP</h2>` and a `<RouterLink class="back">` to `/east`;
   for a stop that isn't on the line, `<p class="lost">No stop called STOP
   on the East line.</p>` instead of the welcome).
2. Add **East** to the menu in `App.vue` and to the list on the home page.
3. **Real platforms only:** a `router.beforeEach` guard in
   `createAppRouter` that sends any South platform that isn't 1 to 4 to
   `/south/1`, however you got there (also from `/south/1` to `/south/0`).
4. **Lost property:** a catch-all route to `LostStation.vue`:
   `<h2>Lost?</h2>`, `<p class="lost">There's no station at ADDRESS.</p>`
   (the address from `route.fullPath`) and a `RouterLink` home.

## Done when

All 12 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Found |
|-------|-------|
| at `/east`, click Castle | the address is `/east/Castle`; `h2` is `Welcome to Castle` |
| go to `/south/9` | the address is `/south/1` |
| go to `/moon` | `.lost` is `There's no station at /moon.` |

```bash
npm test
```

## Stretch goal

Give each route a `meta: { title: "..." }` and set `document.title` in a
global `router.afterEach` guard, so the browser tab names the station.

## Reflect

- Why does `route.params.platform` arrive as text, not a number?
- Refresh the page on `/east/Castle` with `npm run dev`: it works. What
  would a plain file server do with that address? (Assignment 70's server
  has to deal with it.)

## Hints

<details><summary>Hint 1</summary>

New routes in the `routes` array:
`{ path: "/east", name: "east", component: EastLine }` and
`{ path: "/east/:stop", name: "east-stop", component: EastStop }`.

</details>

<details><summary>Hint 2</summary>

In `EastStop.vue`, `const route = useRoute();` then in the template
`v-if="EAST_STOPS.includes(route.params.stop)"` (import `EAST_STOPS` in the
script so the template can use it).

</details>

<details><summary>Hint 3</summary>

```javascript
const router = createRouter({ history, routes });
router.beforeEach((to) => {
  if (to.name === "south" && !PLATFORMS.includes(Number(to.params.platform))) return "/south/1";
  return true;
});
return router;
```

and the catch-all last in `routes`: `{ path: "/:pathMatch(.*)*", name: "lost", component: LostStation }`.

</details>
