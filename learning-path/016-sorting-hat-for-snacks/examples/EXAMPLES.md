# Examples: 016 The Sorting Hat for Snacks

Each case calls one function from `snack_sort.py`. The sample `SNACKS` list is: popcorn (rating 4, price 1.5), chocolate (5, 3.0), apple (3, 0.5), Mochi (5, 2.5), crisps (2, 1.5).

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| By rating (already works) | `by_rating([{'name': 'popcorn', 'rating': 4, 'price': 1.5}, {'name': 'chocolate', 'rating': 5, 'price': 3.0}, {'name': 'apple', 'rating': 3, 'price': 0.5}, {'name': 'Mochi', 'rating': 5, 'price': 2.5}, {'name': 'crisps', 'rating': 2, 'price': 1.5}])` | `['Mochi', 'chocolate', 'popcorn', 'apple', 'crisps']` |
| By price | `by_price([{'name': 'popcorn', 'rating': 4, 'price': 1.5}, {'name': 'chocolate', 'rating': 5, 'price': 3.0}, {'name': 'apple', 'rating': 3, 'price': 0.5}, {'name': 'Mochi', 'rating': 5, 'price': 2.5}, {'name': 'crisps', 'rating': 2, 'price': 1.5}])` | `['apple', 'crisps', 'popcorn', 'Mochi', 'chocolate']` |
| By name, ignoring capitals | `by_name([{'name': 'popcorn', 'rating': 4, 'price': 1.5}, {'name': 'chocolate', 'rating': 5, 'price': 3.0}, {'name': 'apple', 'rating': 3, 'price': 0.5}, {'name': 'Mochi', 'rating': 5, 'price': 2.5}, {'name': 'crisps', 'rating': 2, 'price': 1.5}])` | `['apple', 'chocolate', 'crisps', 'Mochi', 'popcorn']` |
| Top 2 | `top([{'name': 'popcorn', 'rating': 4, 'price': 1.5}, {'name': 'chocolate', 'rating': 5, 'price': 3.0}, {'name': 'apple', 'rating': 3, 'price': 0.5}, {'name': 'Mochi', 'rating': 5, 'price': 2.5}, {'name': 'crisps', 'rating': 2, 'price': 1.5}], 2)` | `['Mochi', 'chocolate']` |
| Top, with the default of 3 | `top([{'name': 'popcorn', 'rating': 4, 'price': 1.5}, {'name': 'chocolate', 'rating': 5, 'price': 3.0}, {'name': 'apple', 'rating': 3, 'price': 0.5}, {'name': 'Mochi', 'rating': 5, 'price': 2.5}, {'name': 'crisps', 'rating': 2, 'price': 1.5}])` | `['Mochi', 'chocolate', 'popcorn']` |
| Best value | `best_value([{'name': 'popcorn', 'rating': 4, 'price': 1.5}, {'name': 'chocolate', 'rating': 5, 'price': 3.0}, {'name': 'apple', 'rating': 3, 'price': 0.5}, {'name': 'Mochi', 'rating': 5, 'price': 2.5}, {'name': 'crisps', 'rating': 2, 'price': 1.5}])` | `'apple'` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Top more than there are | `top([{'name': 'fig', 'rating': 4, 'price': 1.0}, {'name': 'date', 'rating': 4, 'price': 1.2}], 10)` | `['date', 'fig']` |
| Same price: alphabetical | `by_price([{'name': 'nuts', 'rating': 3, 'price': 2.0}, {'name': 'kiwi', 'rating': 4, 'price': 2.0}, {'name': 'brie', 'rating': 5, 'price': 2.0}])` | `['brie', 'kiwi', 'nuts']` |
| A free snack is skipped | `best_value([{'name': 'free sample', 'rating': 1, 'price': 0}, {'name': 'pretzel', 'rating': 3, 'price': 1.0}])` | `'pretzel'` |
| No snacks at all | `best_value([])` | `None` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Top 0 | `top([{'name': 'fig', 'rating': 4, 'price': 1.0}], 0)` | `[]` |
| Top -2 | `top([{'name': 'fig', 'rating': 4, 'price': 1.0}], -2)` | `[]` |
| A snack without a price | `by_price([{'name': 'mystery', 'rating': 3}])` | raises `KeyError` |
