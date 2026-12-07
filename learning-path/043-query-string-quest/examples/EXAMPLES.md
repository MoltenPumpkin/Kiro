# Examples: 043 Query String Quest

`parse_query` cases call the function directly. The other cases start your server and send real requests (see assignment 41).

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Parsing a query | `parse_query('/api/treasure?island=skull&max=3')` | `{'island': 'skull', 'max': '3'}` |

### Skull Island's best 3

Request 1:

```http
GET /api/treasure?island=skull&max=3
```

Answer 1:

```text
200 application/json

[{"item": "gold crown", "island": "Skull", "value": 90}, {"item": "ruby ring", "island": "Skull", "value": 75}, {"item": "silver goblet", "island": "Skull", "value": 40}]
```

### A space written as +

Request 1:

```http
GET /api/treasure?island=Turtle+Bay
```

Answer 1:

```text
200 application/json

[{"item": "pearl necklace", "island": "Turtle Bay", "value": 60}, {"item": "glass eye", "island": "Turtle Bay", "value": 40}, {"item": "brass compass", "island": "Turtle Bay", "value": 25}]
```

### A minimum value

Request 1:

```http
GET /api/treasure?min_value=55&max=10
```

Answer 1:

```text
200 application/json

[{"item": "gold crown", "island": "Skull", "value": 90}, {"item": "emerald", "island": "Parrot", "value": 80}, {"item": "ruby ring", "island": "Skull", "value": 75}, {"item": "pearl necklace", "island": "Turtle Bay", "value": 60}, {"item": "map fragment", "island": "Parrot", "value": 55}]
```

### No query: the top 5

Request 1:

```http
GET /api/treasure
```

Answer 1:

```text
200 application/json

[{"item": "gold crown", "island": "Skull", "value": 90}, {"item": "emerald", "island": "Parrot", "value": 80}, {"item": "ruby ring", "island": "Skull", "value": 75}, {"item": "pearl necklace", "island": "Turtle Bay", "value": 60}, {"item": "map fragment", "island": "Parrot", "value": 55}]
```

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Percent-encoding, repeats and blanks | `parse_query('/api/treasure?island=Turtle%20Bay&max=2&max=9&note=')` | `{'island': 'Turtle Bay', 'max': '2', 'note': ''}` |
| No query string at all | `parse_query('/api/treasure')` | `{}` |

### An island with no treasure, and ties

Request 1:

```http
GET /api/treasure?island=Atlantis
```

Answer 1:

```text
200 application/json

[]
```

Request 2:

```http
GET /api/treasure?min_value=40&max=20&island=turtle%20bay
```

Answer 2:

```text
200 application/json

[{"item": "pearl necklace", "island": "Turtle Bay", "value": 60}, {"item": "glass eye", "island": "Turtle Bay", "value": 40}]
```

## Invalid input

### Max out of range

Request 1:

```http
GET /api/treasure?max=0
```

Answer 1:

```text
400 application/json

{"error": "max must be a whole number from 1 to 20"}
```

Request 2:

```http
GET /api/treasure?max=21
```

Answer 2:

```text
400 application/json

{"error": "max must be a whole number from 1 to 20"}
```

### Max that isn't a number

Request 1:

```http
GET /api/treasure?max=lots
```

Answer 1:

```text
400 application/json

{"error": "max must be a whole number from 1 to 20"}
```

Request 2:

```http
GET /api/treasure?max=
```

Answer 2:

```text
400 application/json

{"error": "max must be a whole number from 1 to 20"}
```

### A bad minimum

Request 1:

```http
GET /api/treasure?min_value=heaps
```

Answer 1:

```text
400 application/json

{"error": "min_value must be a whole number"}
```

### The wrong path

Request 1:

```http
GET /api/gold?island=skull
```

Answer 1:

```text
404 application/json

{"error": "nothing at /api/gold"}
```
