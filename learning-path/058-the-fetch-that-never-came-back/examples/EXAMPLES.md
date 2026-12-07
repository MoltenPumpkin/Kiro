# Examples: 058 The Fetch That Never Came Back

Each case opens `index.html` in Chromium and types into the form. A fake server answers the page's `/api/` requests (listed in each case); anything else gets a 404. `requests` lists the requests the page made.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Oslo

The fake server answers (anything else gets a 404):

```text
GET /api/weather?city=Oslo -> 200 {"city": "Oslo", "temperature": 3, "sky": "cloudy"}
```

Steps, and what each check found:

```text
open index.html
fill #city Oslo
click #go
text #result   ->   "Oslo: 3°C, cloudy"
text #error   ->   ""
```

### Cairo

The fake server answers (anything else gets a 404):

```text
GET /api/weather?city=Cairo -> 200 {"city": "Cairo", "temperature": 24, "sky": "sunny"}
```

Steps, and what each check found:

```text
open index.html
fill #city Cairo
press #city Enter
text #result   ->   "Cairo: 24°C, sunny"
```

### A name with spaces

The fake server answers (anything else gets a 404):

```text
GET /api/weather?city=Rio%20de%20Janeiro -> 200 {"city": "Rio de Janeiro", "temperature": 29, "sky": "stormy"}
```

Steps, and what each check found:

```text
open index.html
fill #city Rio de Janeiro
click #go
text #result   ->   "Rio de Janeiro: 29°C, stormy"
requests   ->   ["GET /api/weather?city=Rio%20de%20Janeiro"]
```

### Asking twice

The fake server answers (anything else gets a 404):

```text
GET /api/weather?city=Oslo -> 200 {"city": "Oslo", "temperature": 3, "sky": "cloudy"}
GET /api/weather?city=Cairo -> 200 {"city": "Cairo", "temperature": 24, "sky": "sunny"}
```

Steps, and what each check found:

```text
open index.html
fill #city Oslo
click #go
fill #city Cairo
click #go
text #result   ->   "Cairo: 24°C, sunny"
requests   ->   ["GET /api/weather?city=Oslo", "GET /api/weather?city=Cairo"]
```

## Edge cases

### Spaces around the name

The fake server answers (anything else gets a 404):

```text
GET /api/weather?city=Oslo -> 200 {"city": "Oslo", "temperature": 3, "sky": "cloudy"}
```

Steps, and what each check found:

```text
open index.html
fill #city   Oslo  
click #go
text #result   ->   "Oslo: 3°C, cloudy"
requests   ->   ["GET /api/weather?city=Oslo"]
```

### Nothing typed

Steps, and what each check found:

```text
open index.html
click #go
text #error   ->   "Type a city first."
requests   ->   []
```

### An error, then a good answer

The fake server answers (anything else gets a 404):

```text
GET /api/weather?city=Oslo -> 200 {"city": "Oslo", "temperature": 3, "sky": "cloudy"}
```

Steps, and what each check found:

```text
open index.html
click #go
fill #city Oslo
click #go
text #result   ->   "Oslo: 3°C, cloudy"
text #error   ->   ""
```

## Invalid input

### A city the server doesn't know

The fake server answers (anything else gets a 404):

```text
GET /api/weather?city=Atlantis -> 404 {"error": "no such city: Atlantis"}
```

Steps, and what each check found:

```text
open index.html
fill #city Atlantis
click #go
text #result   ->   ""
text #error   ->   "no such city: Atlantis"
```

### The server breaks

The fake server answers (anything else gets a 404):

```text
GET /api/weather?city=Oslo -> 500 {}
```

Steps, and what each check found:

```text
open index.html
fill #city Oslo
click #go
text #result   ->   ""
text #error   ->   "Request failed (500)"
```

### No uncaught errors

The fake server answers (anything else gets a 404):

```text
GET /api/weather?city=Atlantis -> 404 {"error": "no such city: Atlantis"}
```

Steps, and what each check found:

```text
open index.html
fill #city Atlantis
click #go
errors   ->   []
```
