# Examples: 045 Post Office Parcels

Each case starts your server and sends real requests (see assignment 41). The server starts with parcels 1 (to Grace) and 2 (to Alan) every time. A `json` body is sent as JSON; a `body` is sent as plain text.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Send a parcel

Request 1:

```http
POST /api/parcels

{"to": "Ada", "weight": 2.5}
```

Answer 1:

```text
201 application/json

{"id": 3, "to": "Ada", "weight": 2.5}
```

Request 2:

```http
GET /api/parcels
```

Answer 2:

```text
200 application/json

[{"id": 1, "to": "Grace", "weight": 1.5}, {"id": 2, "to": "Alan", "weight": 12}, {"id": 3, "to": "Ada", "weight": 2.5}]
```

### Change a weight

Request 1:

```http
PUT /api/parcels/1

{"weight": 4}
```

Answer 1:

```text
200 application/json

{"id": 1, "to": "Grace", "weight": 4}
```

Request 2:

```http
GET /api/parcels/1
```

Answer 2:

```text
200 application/json

{"id": 1, "to": "Grace", "weight": 4}
```

### Change both fields

Request 1:

```http
PUT /api/parcels/2

{"to": "Alan Turing", "weight": 11}
```

Answer 1:

```text
200 application/json

{"id": 2, "to": "Alan Turing", "weight": 11}
```

### Two new parcels get new ids

Request 1:

```http
POST /api/parcels

{"to": "Ada", "weight": 1}
```

Answer 1:

```text
201 application/json

{"id": 3, "to": "Ada", "weight": 1}
```

Request 2:

```http
POST /api/parcels

{"to": "Bo", "weight": 3}
```

Answer 2:

```text
201 application/json

{"id": 4, "to": "Bo", "weight": 3}
```

## Edge cases

### Names are stripped, 30 kg is allowed

Request 1:

```http
POST /api/parcels

{"to": "  Cy  ", "weight": 30}
```

Answer 1:

```text
201 application/json

{"id": 3, "to": "Cy", "weight": 30}
```

### An empty change

Request 1:

```http
PUT /api/parcels/1

{}
```

Answer 1:

```text
200 application/json

{"id": 1, "to": "Grace", "weight": 1.5}
```

### A parcel that doesn't exist

Request 1:

```http
PUT /api/parcels/9

{"weight": 1}
```

Answer 1:

```text
404 application/json

{"error": "no parcel 9"}
```

## Invalid input

### Bad weights

Request 1:

```http
POST /api/parcels

{"to": "Ada", "weight": 0}
```

Answer 1:

```text
400 application/json

{"error": "'weight' must be above 0 and at most 30"}
```

Request 2:

```http
POST /api/parcels

{"to": "Ada", "weight": 31}
```

Answer 2:

```text
400 application/json

{"error": "'weight' must be above 0 and at most 30"}
```

Request 3:

```http
POST /api/parcels

{"to": "Ada", "weight": true}
```

Answer 3:

```text
400 application/json

{"error": "'weight' must be a number"}
```

Request 4:

```http
POST /api/parcels

{"to": "Ada", "weight": "2"}
```

Answer 4:

```text
400 application/json

{"error": "'weight' must be a number"}
```

Request 5:

```http
GET /api/parcels
```

Answer 5:

```text
200 application/json

[{"id": 1, "to": "Grace", "weight": 1.5}, {"id": 2, "to": "Alan", "weight": 12}]
```

### Missing and unknown fields

Request 1:

```http
POST /api/parcels

{"weight": 2}
```

Answer 1:

```text
400 application/json

{"error": "'to' must be a name"}
```

Request 2:

```http
POST /api/parcels

{"to": "  ", "weight": 2}
```

Answer 2:

```text
400 application/json

{"error": "'to' must be a name"}
```

Request 3:

```http
PUT /api/parcels/1

{"colour": "red"}
```

Answer 3:

```text
400 application/json

{"error": "unknown field 'colour'"}
```

### A body that isn't JSON

Request 1:

```http
POST /api/parcels

to=Ada
```

Answer 1:

```text
400 application/json

{"error": "the body must be JSON"}
```

### JSON that isn't an object

Request 1:

```http
POST /api/parcels

["Ada", 2]
```

Answer 1:

```text
400 application/json

{"error": "the body must be a JSON object"}
```

Request 2:

```http
POST /api/parcels
```

Answer 2:

```text
400 application/json

{"error": "'to' must be a name"}
```
