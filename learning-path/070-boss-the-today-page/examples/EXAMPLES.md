# Examples: 070 Boss: The Today Page

Each case mounts `App.vue` with your router and a fresh Pinia, with the clock at 9 am on Monday 7 December 2026, and a fake API (listed in each case) in place of `server.py`. `requests` lists the requests the page sent since the last time it was checked.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Today's cards

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "aggregate": "sum"}, {"name": "Stretch", "kind": "boolean", "aggregate": "last"}, {"name": "Weight", "kind": "number", "aggregate": "last"}]
GET /api/day?metric=Water&date=2026-12-07 -> 200 {"value": 2, "entries": 2}
GET /api/day?metric=Stretch&date=2026-12-07 -> 200 {"value": null, "entries": 0}
GET /api/day?metric=Weight&date=2026-12-07 -> 200 {"value": 80.5, "entries": 1}
```

Steps, and what each check found:

```text
mount src/App.vue
requests   ->   ["GET /api/metrics", "GET /api/day?metric=Water&date=2026-12-07", "GET /api/day?metric=Stretch&date=2026-12-07", "GET /api/day?metric=Weight&date=2026-12-07"]
text .date-title   ->   "Monday 7 December 2026"
texts .card .name   ->   ["Water", "Stretch", "Weight"]
text .card.count .value   ->   "2"
text .card.boolean .mark   ->   "Mark done"
value .card.number .number-input   ->   "80.5"
attr .next-day disabled   ->   ""
count .today-link   ->   0
count .message   ->   0
```

### One more glass

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "aggregate": "sum"}]
GET /api/day?metric=Water&date=2026-12-07 -> 200 {"value": 2, "entries": 2}
POST /api/log -> 200 {"value": 3, "entries": 3}
```

Steps, and what each check found:

```text
mount src/App.vue
requests   ->   ["GET /api/metrics", "GET /api/day?metric=Water&date=2026-12-07"]
click .plus
requests   ->   ["POST /api/log {\"metric\":\"Water\",\"date\":\"2026-12-07\",\"mode\":\"add\",\"value\":1}"]
text .value   ->   "3"
click .minus
requests   ->   ["POST /api/log {\"metric\":\"Water\",\"date\":\"2026-12-07\",\"mode\":\"add\",\"value\":-1}"]
```

### Mark done

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Stretch", "kind": "boolean", "aggregate": "last"}]
GET /api/day?metric=Stretch&date=2026-12-07 -> 200 {"value": null, "entries": 0}
POST /api/log -> 200 {"value": 1, "entries": 1}
```

Steps, and what each check found:

```text
mount src/App.vue
requests   ->   ["GET /api/metrics", "GET /api/day?metric=Stretch&date=2026-12-07"]
click .mark
requests   ->   ["POST /api/log {\"metric\":\"Stretch\",\"date\":\"2026-12-07\",\"mode\":\"set\",\"value\":1}"]
text .mark   ->   "Done"
classes .card   ->   ["boolean", "card", "done"]
```

### Typing a number

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Weight", "kind": "number", "aggregate": "last"}]
GET /api/day?metric=Weight&date=2026-12-07 -> 200 {"value": null, "entries": 0}
POST /api/log -> 200 {"value": 79.9, "entries": 1}
```

Steps, and what each check found:

```text
mount src/App.vue
requests   ->   ["GET /api/metrics", "GET /api/day?metric=Weight&date=2026-12-07"]
fill .number-input 79.9
press .number-input Enter
requests   ->   ["POST /api/log {\"metric\":\"Weight\",\"date\":\"2026-12-07\",\"mode\":\"set\",\"value\":79.9}"]
value .number-input   ->   "79.9"
```

### The day before

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "aggregate": "sum"}]
GET /api/day?metric=Water&date=2026-12-07 -> 200 {"value": 2, "entries": 2}
GET /api/day?metric=Water&date=2026-12-06 -> 200 {"value": 7, "entries": 5}
```

Steps, and what each check found:

```text
mount src/App.vue
requests   ->   ["GET /api/metrics", "GET /api/day?metric=Water&date=2026-12-07"]
click .prev-day
route   ->   "/day/2026-12-06"
requests   ->   ["GET /api/metrics", "GET /api/day?metric=Water&date=2026-12-06"]
text .date-title   ->   "Sunday 6 December 2026"
text .value   ->   "7"
attr .next-day disabled   ->   null
text .today-link   ->   "Back to today"
```

### The day popup

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "aggregate": "sum"}, {"name": "Stretch", "kind": "boolean", "aggregate": "last"}, {"name": "Weight", "kind": "number", "aggregate": "last"}]
GET /api/day?metric=Water&date=2026-12-07 -> 200 {"value": 2, "entries": 2}
GET /api/day?metric=Stretch&date=2026-12-07 -> 200 {"value": 1, "entries": 1}
GET /api/day?metric=Weight&date=2026-12-07 -> 200 {"value": null, "entries": 0}
```

Steps, and what each check found:

```text
mount src/App.vue
click .date-title
text .modal h2   ->   "Monday 7 December 2026"
texts .summary li   ->   ["Water: 2 (2 entries)", "Stretch: Yes (1 entries)", "Weight: – (0 entries)"]
press body Escape
count .modal   ->   0
```

## Edge cases

### Back to today

Mounted with the router from `src/router.js`, starting at `/day/2026-12-01`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "aggregate": "sum"}]
GET /api/day?metric=Water&date=2026-12-01 -> 200 {"value": null, "entries": 0}
GET /api/day?metric=Water&date=2026-12-07 -> 200 {"value": 2, "entries": 2}
```

Steps, and what each check found:

```text
mount src/App.vue
text .date-title   ->   "Tuesday 1 December 2026"
text .value   ->   "0"
attr .minus disabled   ->   ""
click .today-link
route   ->   "/"
text .date-title   ->   "Monday 7 December 2026"
text .value   ->   "2"
```

### Across a month

Mounted with the router from `src/router.js`, starting at `/day/2026-12-01`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 []
```

Steps, and what each check found:

```text
mount src/App.vue
click .prev-day
route   ->   "/day/2026-11-30"
text .date-title   ->   "Monday 30 November 2026"
click .next-day
click .next-day
route   ->   "/day/2026-12-02"
```

### A name that needs encoding

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Tea & Coffee", "kind": "count", "aggregate": "sum"}]
GET /api/day?metric=Tea%20%26%20Coffee&date=2026-12-07 -> 200 {"value": 4, "entries": 4}
```

Steps, and what each check found:

```text
mount src/App.vue
requests   ->   ["GET /api/metrics", "GET /api/day?metric=Tea%20%26%20Coffee&date=2026-12-07"]
text .value   ->   "4"
```

### No metrics yet

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 []
```

Steps, and what each check found:

```text
mount src/App.vue
text .message   ->   "No metrics yet."
count .card   ->   0
```

## Invalid input

### Not a real day

Mounted with the router from `src/router.js`, starting at `/day/2026-02-30`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

Steps, and what each check found:

```text
mount src/App.vue
text .message   ->   "That's not a day you can log: 2026-02-30"
count .card   ->   0
count .prev-day   ->   0
requests   ->   []
```

### A day in the future

Mounted with the router from `src/router.js`, starting at `/day/2026-12-25`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

Steps, and what each check found:

```text
mount src/App.vue
text .message   ->   "That's not a day you can log: 2026-12-25"
requests   ->   []
go /somewhere/else
route   ->   "/"
```

### Words in a number box

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Weight", "kind": "number", "aggregate": "last"}]
GET /api/day?metric=Weight&date=2026-12-07 -> 200 {"value": 80.5, "entries": 1}
```

Steps, and what each check found:

```text
mount src/App.vue
requests   ->   ["GET /api/metrics", "GET /api/day?metric=Weight&date=2026-12-07"]
fill .number-input lots
press .number-input Enter
text .card-error   ->   "Type a number."
requests   ->   []
```

### When the server says no

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "aggregate": "sum"}]
GET /api/day?metric=Water&date=2026-12-07 -> 200 {"value": 2, "entries": 2}
POST /api/log -> 500 {"error": "database is locked"}
```

Steps, and what each check found:

```text
mount src/App.vue
click .plus
text .message   ->   "database is locked"
text .value   ->   "2"
```
