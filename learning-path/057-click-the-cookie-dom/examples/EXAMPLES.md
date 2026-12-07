# Examples: 057 Click the Cookie

Each case opens `index.html` in Chromium (served by a small web server), then follows the steps. Steps like `text #count` record what they find; the arrow shows what was found. Every case starts with empty localStorage.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### The page opens

Steps, and what each check found:

```text
open index.html
text #count   ->   "0 cookies"
text #per-click   ->   "+1 per click"
attr #upgrade disabled   ->   ""
errors   ->   []
```

### One click

Steps, and what each check found:

```text
open index.html
click #cookie
text #count   ->   "1 cookie"
```

### Three clicks

Steps, and what each check found:

```text
open index.html
click #cookie
click #cookie
click #cookie
text #count   ->   "3 cookies"
```

### Buying a grandma

Steps, and what each check found:

```text
open index.html
click #cookie
click #cookie
click #cookie
click #cookie
click #cookie
click #cookie
click #cookie
click #cookie
click #cookie
click #cookie
attr #upgrade disabled   ->   null
click #upgrade
text #count   ->   "0 cookies"
text #upgrade   ->   "Buy a grandma (cost 20)"
text #per-click   ->   "+2 per click"
click #cookie
text #count   ->   "2 cookies"
```

### Starting again

Steps, and what each check found:

```text
open index.html
click #cookie
click #cookie
click #reset
text #count   ->   "0 cookies"
```

## Edge cases

### Remembered after a reload

Steps, and what each check found:

```text
open index.html
click #cookie
click #cookie
reload
text #count   ->   "2 cookies"
eval localStorage.getItem('cookie-game')   ->   "{\"cookies\":2,\"perClick\":1,\"cost\":10}"
```

### Can't afford it yet

a disabled button ignores clicks, even from a script

Steps, and what each check found:

```text
open index.html
click #cookie
eval document.querySelector('#upgrade').click()   ->   null
text #count   ->   "1 cookie"
text #upgrade   ->   "Buy a grandma (cost 10)"
```

### Loading a saved game

Steps, and what each check found:

```text
open index.html
eval localStorage.setItem('cookie-game', JSON.stringify({cookies: 25, perClick: 3, cost: 40}))   ->   null
reload
text #count   ->   "25 cookies"
text #per-click   ->   "+3 per click"
text #upgrade   ->   "Buy a grandma (cost 40)"
attr #upgrade disabled   ->   ""
```

## Invalid input

### Garbage in storage

Steps, and what each check found:

```text
open index.html
eval localStorage.setItem('cookie-game', 'lots')   ->   null
reload
text #count   ->   "0 cookies"
errors   ->   []
```

### Negative cookies in storage

Steps, and what each check found:

```text
open index.html
eval localStorage.setItem('cookie-game', JSON.stringify({cookies: -5, perClick: 1, cost: 10}))   ->   null
reload
text #count   ->   "0 cookies"
```

### Half a state in storage

Steps, and what each check found:

```text
open index.html
eval localStorage.setItem('cookie-game', JSON.stringify({cookies: 7}))   ->   null
reload
text #count   ->   "0 cookies"
text #per-click   ->   "+1 per click"
```
