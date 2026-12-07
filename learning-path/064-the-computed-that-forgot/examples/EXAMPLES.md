# Examples: 064 The Computed That Forgot

Each case mounts your `ShoppingCart.vue` with some items to start with (its `start` prop). `errors` lists any errors Vue reported (an empty list is good).

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### The cart at the start

Steps, and what each check found:

```text
mount src/components/ShoppingCart.vue with props {"start": [{"name": "Crisps", "price": 1.5, "qty": 2}, {"name": "Lemonade", "price": 2.25, "qty": 1}]}
texts .item .name   ->   ["Crisps", "Lemonade"]
text .count   ->   "3 items"
text .total   ->   "Total: $5.25"
count .gift   ->   0
errors   ->   []
```

### Adding one more

Steps, and what each check found:

```text
mount src/components/ShoppingCart.vue with props {"start": [{"name": "Crisps", "price": 1.5, "qty": 2}, {"name": "Lemonade", "price": 2.25, "qty": 1}]}
click .more
text .count   ->   "4 items"
text .total   ->   "Total: $6.75"
```

### Removing an item

Steps, and what each check found:

```text
mount src/components/ShoppingCart.vue with props {"start": [{"name": "Crisps", "price": 1.5, "qty": 2}, {"name": "Lemonade", "price": 2.25, "qty": 1}]}
click .remove
texts .item .name   ->   ["Lemonade"]
text .count   ->   "1 item"
text .total   ->   "Total: $2.25"
```

### Over $20 at the start

Steps, and what each check found:

```text
mount src/components/ShoppingCart.vue with props {"start": [{"name": "Cake", "price": 12, "qty": 1}, {"name": "Juice", "price": 9, "qty": 1}]}
count .gift   ->   1
texts .item .name   ->   ["Cake", "Juice", "Free sticker"]
text .total   ->   "Total: $21.00"
errors   ->   []
```

### Going over $20

Steps, and what each check found:

```text
mount src/components/ShoppingCart.vue with props {"start": [{"name": "Cake", "price": 12, "qty": 1}, {"name": "Juice", "price": 4, "qty": 1}]}
count .gift   ->   0
click .item:nth-child(2) .more
count .gift   ->   1
text .total   ->   "Total: $20.00"
errors   ->   []
```

## Edge cases

### Exactly $20

Steps, and what each check found:

```text
mount src/components/ShoppingCart.vue with props {"start": [{"name": "Pizza", "price": 10, "qty": 2}]}
count .gift   ->   1
text .total   ->   "Total: $20.00"
```

### Dropping back under $20

Steps, and what each check found:

```text
mount src/components/ShoppingCart.vue with props {"start": [{"name": "Cake", "price": 12, "qty": 1}, {"name": "Juice", "price": 9, "qty": 1}]}
click .item:nth-child(2) .remove
count .gift   ->   0
texts .item .name   ->   ["Cake"]
errors   ->   []
```

### An empty cart

Steps, and what each check found:

```text
mount src/components/ShoppingCart.vue with props {"start": []}
text .empty   ->   "Your cart is empty."
text .count   ->   "0 items"
text .total   ->   "Total: $0.00"
```

## Invalid input

### Typing a quantity

the box gives text; the cart must keep numbers

Steps, and what each check found:

```text
mount src/components/ShoppingCart.vue with props {"start": [{"name": "Crisps", "price": 1.5, "qty": 2}]}
fill .qty 3
click .more
value .qty   ->   "4"
text .count   ->   "4 items"
text .total   ->   "Total: $6.00"
```

### Emptying the cart

Steps, and what each check found:

```text
mount src/components/ShoppingCart.vue with props {"start": [{"name": "Crisps", "price": 1.5, "qty": 2}]}
click .remove
text .empty   ->   "Your cart is empty."
text .count   ->   "0 items"
```
