# Examples: 069 Vue Router Railway

Each case mounts `App.vue` with your router (from `src/router.js`, with a pretend history) starting at some address. `route` reads the current address; `go` moves to one, as typing it in the address bar would.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### The home station

Mounted with the router from `src/router.js`, starting at `/`.

Steps, and what each check found:

```text
mount src/App.vue
text main h2   ->   "All stations"
texts nav a   ->   ["Home", "North", "South", "East"]
texts .lines a   ->   ["North Station", "South Station", "East Line"]
```

### Taking a link

Mounted with the router from `src/router.js`, starting at `/`.

Steps, and what each check found:

```text
mount src/App.vue
click nav a[href='/north']
route   ->   "/north"
text main h2   ->   "North Station"
text nav a.router-link-active   ->   "North"
```

### Next platform

Mounted with the router from `src/router.js`, starting at `/south/2`.

Steps, and what each check found:

```text
mount src/App.vue
text .platform   ->   "Platform 2"
click .next-platform
route   ->   "/south/3"
text .platform   ->   "Platform 3"
```

### The East line

Mounted with the router from `src/router.js`, starting at `/east`.

Steps, and what each check found:

```text
mount src/App.vue
text main h2   ->   "East Line"
texts .stop-link   ->   ["Harbour", "Market", "Castle"]
attr .stop-link href   ->   "/east/Harbour"
click .stops li:nth-child(3) .stop-link
route   ->   "/east/Castle"
text main h2   ->   "Welcome to Castle"
```

### Back up the line

Mounted with the router from `src/router.js`, starting at `/east/Market`.

Steps, and what each check found:

```text
mount src/App.vue
text main h2   ->   "Welcome to Market"
click .back
route   ->   "/east"
text nav a.router-link-active   ->   "East"
```

## Edge cases

### Round to platform 1

Mounted with the router from `src/router.js`, starting at `/south/4`.

Steps, and what each check found:

```text
mount src/App.vue
click .next-platform
route   ->   "/south/1"
text .platform   ->   "Platform 1"
```

### Typing an address

Mounted with the router from `src/router.js`, starting at `/`.

Steps, and what each check found:

```text
mount src/App.vue
go /east/Harbour
text main h2   ->   "Welcome to Harbour"
go /north
text main h2   ->   "North Station"
```

### A stop that isn't on the line

Mounted with the router from `src/router.js`, starting at `/east/Nowhere`.

Steps, and what each check found:

```text
mount src/App.vue
text .lost   ->   "No stop called Nowhere on the East line."
count main h2   ->   0
```

## Invalid input

### Lost property

Mounted with the router from `src/router.js`, starting at `/moon`.

Steps, and what each check found:

```text
mount src/App.vue
text main h2   ->   "Lost?"
text .lost   ->   "There's no station at /moon."
click .home
route   ->   "/"
```

### A deep wrong address

Mounted with the router from `src/router.js`, starting at `/north/pole/igloo`.

Steps, and what each check found:

```text
mount src/App.vue
text .lost   ->   "There's no station at /north/pole/igloo."
```

### Platform 9

Mounted with the router from `src/router.js`, starting at `/south/9`.

Steps, and what each check found:

```text
mount src/App.vue
route   ->   "/south/1"
text .platform   ->   "Platform 1"
```

### Platform abc

Mounted with the router from `src/router.js`, starting at `/`.

Steps, and what each check found:

```text
mount src/App.vue
go /south/abc
route   ->   "/south/1"
go /south/0
route   ->   "/south/1"
```
