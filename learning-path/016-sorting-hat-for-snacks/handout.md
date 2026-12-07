# 016 · The Sorting Hat for Snacks

**Unit 2: Programs that remember** · Assignment 16 of 100 · Type: **Extend** · Time: about 35 minutes

## Mission

The Sorting Hat has retired from school and now sorts snacks. It can already
rank them by rating. Teach it new tricks: sort by price, by name (ignoring
capitals), pick the top N, and find the best value for money.

## What you'll learn

- `sorted(...)` and the `key=` argument.
- **`lambda`**: a tiny, nameless function written in one line.
- Sorting by **several things at once** with a tuple key.
- `reverse=True`, and `max` / `min` with a `key`.

## Why it matters

Kiro sorts constantly: metrics in the order you arranged them, entries
newest first, days in date order for the heatmap. `backend/store.py` sorts
metrics by their saved position and then by name, a two-part sort key just
like the one you'll write here.

## The concept

`sorted(items)` returns a **new**, sorted list (`items.sort()` sorts in
place instead):

```python
sorted([3, 1, 2])                 # [1, 2, 3]
sorted([3, 1, 2], reverse=True)   # [3, 2, 1]
sorted(["b", "C", "a"])           # ['C', 'a', 'b']  (capitals come first!)
```

To sort by something else, pass a `key`: a function that turns each item
into the value to sort by. A **lambda** is a one-line function without a
name: `lambda x: x * 2` means "given x, give back x times 2".

```python
planets = [{"name": "mars", "moons": 2}, {"name": "earth", "moons": 1}]
sorted(planets, key=lambda p: p["moons"])     # earth first, then mars
sorted(["b", "C", "a"], key=lambda s: s.lower())   # ['a', 'b', 'C']
```

A **tuple** is a fixed group of values in round brackets, like `(2, "mars")`.
Tuples compare item by item: first by the first value, and only on a tie by
the next. That makes multi-level sorting easy. To sort a number in
**descending** order inside a tuple key, make it negative:

```python
# most moons first; on a tie, alphabetical by name
sorted(planets, key=lambda p: (-p["moons"], p["name"]))
```

`max` and `min` accept a key too, and return the first best item on a tie:

```python
max(planets, key=lambda p: p["moons"])   # {'name': 'mars', 'moons': 2}
```

## Your tasks

`starter/snack_sort.py` has a working `by_rating`. Add four more functions
(their docstrings give the details). They all return snack **names**:

1. `by_price(snacks)`: cheapest first; same price → alphabetical.
2. `by_name(snacks)`: alphabetical, ignoring capitals.
3. `top(snacks, n=3)`: the `n` best rated (in `by_rating` order); `[]` if
   `n` is 0 or less.
4. `best_value(snacks)`: the name with the highest rating per unit of price,
   skipping free snacks (price 0); `None` if there's nothing to compare.

## Done when

All 13 cases in `examples/EXAMPLES.md` pass. Three of them (with the sample
`SNACKS`):

| Call | Result |
|------|--------|
| `by_price(SNACKS)` | `['apple', 'crisps', 'popcorn', 'Mochi', 'chocolate']` |
| `top(SNACKS, 2)` | `['Mochi', 'chocolate']` |
| `best_value([])` | `None` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Write `by_rating_then_price(snacks)`: best rated first, and among equal
ratings the cheapest first.

## Reflect

- Why does `sorted(["b", "C", "a"])` put `"C"` first?
- `top` reuses `by_rating`. What would you have to change if the ranking
  rules changed, and how many places would that be?

## Hints

<details><summary>Hint 1</summary>

`by_price`: `sorted(snacks, key=lambda s: (s["price"], s["name"]))`, then
take the names with a comprehension.

</details>

<details><summary>Hint 2</summary>

`top`: slicing works on lists too: `by_rating(snacks)[:n]`. Check `n <= 0`
first.

</details>

<details><summary>Hint 3</summary>

`best_value`: first make a list of the snacks with `price > 0`. If it's
empty, return `None`; otherwise
`max(priced, key=lambda s: s["rating"] / s["price"])["name"]`.

</details>
