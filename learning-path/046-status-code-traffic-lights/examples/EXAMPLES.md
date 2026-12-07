# Examples: 046 Status Code Traffic Lights

Each case starts your server and sends real requests (see assignment 41). The shop starts with a mug (8), a tote (12) and a badge (2) every time. These cases pass before AND after the refactor.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### List and get

Request 1:

```http
GET /api/items
```

Answer 1:

```text
200 application/json

[{"name": "badge", "price": 2}, {"name": "mug", "price": 8}, {"name": "tote", "price": 12}]
```

Request 2:

```http
GET /api/items/tote
```

Answer 2:

```text
200 application/json

{"name": "tote", "price": 12}
```

### Add an item

Request 1:

```http
POST /api/items

{"name": "poster", "price": 15}
```

Answer 1:

```text
201 application/json

{"name": "poster", "price": 15}
```

### Change a price

Request 1:

```http
PUT /api/items/mug

{"price": 9}
```

Answer 1:

```text
200 application/json

{"name": "mug", "price": 9}
```

### Delete an item

Request 1:

```http
DELETE /api/items/badge
```

Answer 1:

```text
200 application/json

{"deleted": "badge"}
```

Request 2:

```http
GET /api/items
```

Answer 2:

```text
200 application/json

[{"name": "mug", "price": 8}, {"name": "tote", "price": 12}]
```

### The average price

Request 1:

```http
GET /api/stats/average-price
```

Answer 1:

```text
200 application/json

{"average": 7.33}
```

## Edge cases

### Something that isn't there

Request 1:

```http
GET /api/items/hat
```

Answer 1:

```text
404 application/json

{"error": "no item 'hat'"}
```

Request 2:

```http
PUT /api/items/hat

{"price": 3}
```

Answer 2:

```text
404 application/json

{"error": "no item 'hat'"}
```

Request 3:

```http
DELETE /api/items/hat
```

Answer 3:

```text
404 application/json

{"error": "no item 'hat'"}
```

### A duplicate

Request 1:

```http
POST /api/items

{"name": "mug", "price": 5}
```

Answer 1:

```text
409 application/json

{"error": "'mug' already exists"}
```

### A server bug

the average of no prices divides by zero

Request 1:

```http
DELETE /api/items/mug
```

Answer 1:

```text
200 application/json

{"deleted": "mug"}
```

Request 2:

```http
DELETE /api/items/tote
```

Answer 2:

```text
200 application/json

{"deleted": "tote"}
```

Request 3:

```http
DELETE /api/items/badge
```

Answer 3:

```text
200 application/json

{"deleted": "badge"}
```

Request 4:

```http
GET /api/stats/average-price
```

Answer 4:

```text
500 application/json

{"error": "server error"}
```

## Invalid input

### Bad prices

Request 1:

```http
POST /api/items

{"name": "hat", "price": 0}
```

Answer 1:

```text
400 application/json

{"error": "price must be a whole number from 1 to 500"}
```

Request 2:

```http
PUT /api/items/mug

{"price": "9"}
```

Answer 2:

```text
400 application/json

{"error": "price must be a whole number from 1 to 500"}
```

### Bad names

Request 1:

```http
POST /api/items

{"name": "Big Hat", "price": 5}
```

Answer 1:

```text
400 application/json

{"error": "name must be lowercase letters"}
```

Request 2:

```http
POST /api/items

{"price": 5}
```

Answer 2:

```text
400 application/json

{"error": "name must be lowercase letters"}
```

### Bad bodies

Request 1:

```http
POST /api/items

hat,5
```

Answer 1:

```text
400 application/json

{"error": "the body must be JSON"}
```

Request 2:

```http
PUT /api/items/mug

[9]
```

Answer 2:

```text
400 application/json

{"error": "the body must be a JSON object"}
```

### The wrong method and path

Request 1:

```http
DELETE /api/items
```

Answer 1:

```text
405 application/json

{"error": "method not allowed"}
```

Request 2:

```http
GET /api/shop
```

Answer 2:

```text
404 application/json

{"error": "nothing at /api/shop"}
```
