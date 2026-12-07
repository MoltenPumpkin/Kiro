# Examples: 067 Slot Machine Modal

Each case mounts `SlotMachine.vue`, with `spins` (the results, in order) and sometimes `coins`. The checks look for the popup anywhere in the page, so they pass before AND after it's teleported.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Before the first spin

Steps, and what each check found:

```text
mount src/components/SlotMachine.vue
texts .reel   ->   ["?", "?", "?"]
text .coins   ->   "10 coins"
count .modal   ->   0
```

### The rules

Steps, and what each check found:

```text
mount src/components/SlotMachine.vue
click .rules
text .modal h2   ->   "How to play"
attr .modal role   ->   "dialog"
attr .modal aria-label   ->   "How to play"
texts .modal_footer button   ->   ["Got it"]
click .modal_footer .ok
count .modal   ->   0
```

### Two of a kind

Steps, and what each check found:

```text
mount src/components/SlotMachine.vue with props {"spins": [["cherry", "cherry", "bell"]]}
click .spin
texts .reel   ->   ["cherry", "cherry", "bell"]
text .modal h2   ->   "You won!"
text .prize   ->   "Two of a kind: +5 coins."
text .coins   ->   "14 coins"
```

### Jackpot

Steps, and what each check found:

```text
mount src/components/SlotMachine.vue with props {"spins": [["seven", "seven", "seven"]]}
click .spin
text .modal h2   ->   "JACKPOT!"
text .prize   ->   "Three of a kind: +50 coins."
text .coins   ->   "59 coins"
texts .modal_footer button   ->   ["Collect"]
```

### No luck

Steps, and what each check found:

```text
mount src/components/SlotMachine.vue with props {"spins": [["cherry", "bell", "seven"]]}
click .spin
count .modal   ->   0
text .coins   ->   "9 coins"
```

## Edge cases

### Spin again from the popup

Steps, and what each check found:

```text
mount src/components/SlotMachine.vue with props {"spins": [["cherry", "cherry", "bell"], ["bell", "seven", "cherry"]]}
click .spin
click .modal_footer .again
count .modal   ->   0
texts .reel   ->   ["bell", "seven", "cherry"]
text .coins   ->   "13 coins"
```

### Escape closes it

Steps, and what each check found:

```text
mount src/components/SlotMachine.vue with props {"spins": [["cherry", "cherry", "bell"]]}
click .spin
press body Escape
count .modal   ->   0
press body Escape
text .coins   ->   "14 coins"
```

### The x button and the backdrop

Steps, and what each check found:

```text
mount src/components/SlotMachine.vue
click .rules
click .modal .close
count .modal   ->   0
click .rules
click .modal_backdrop
count .modal   ->   0
```

### Out of coins

Steps, and what each check found:

```text
mount src/components/SlotMachine.vue with props {"spins": [["cherry", "bell", "seven"]], "coins": 1}
click .spin
text .coins   ->   "0 coins"
attr .spin disabled   ->   ""
click .spin
text .coins   ->   "0 coins"
```

## Invalid input

### Clicking inside the window

only a click on the dark background closes it

Steps, and what each check found:

```text
mount src/components/SlotMachine.vue
click .rules
click .modal_body
click .modal h2
count .modal   ->   1
```

### Other keys

Steps, and what each check found:

```text
mount src/components/SlotMachine.vue
click .rules
press body Enter
press body x
count .modal   ->   1
```
