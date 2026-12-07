# Examples: 011 While the Kettle Boils

Each case runs `kettle.py` and types a list of commands, one per line. Every `> ` in the output is the prompt for one command.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Order, list, serve

Command:

```bash
python3 kettle.py
```

You type (each line ends with Enter):

```
order green tea
order mint
list
serve
list
quit
```

Output:

```text
Tea desk open. Commands: order NAME, list, serve, quit
> Ordered green tea.
> Ordered mint.
> 1. green tea
2. mint
> Serving green tea.
> 1. mint
> Warning: 1 order was never served.
Desk closed.
```

### Undo the newest order

Command:

```bash
python3 kettle.py
```

You type (each line ends with Enter):

```
order mint
undo
quit
```

Output:

```text
Tea desk open. Commands: order NAME, list, serve, quit
> Ordered mint.
> Cancelled mint.
> Desk closed.
```

### Count the queue

Command:

```bash
python3 kettle.py
```

You type (each line ends with Enter):

```
count
order chai
count
order oolong
count
serve
serve
quit
```

Output:

```text
Tea desk open. Commands: order NAME, list, serve, quit
> 0 orders waiting
> Ordered chai.
> 1 order waiting
> Ordered oolong.
> 2 orders waiting
> Serving chai.
> Serving oolong.
> Desk closed.
```

### Boil for 3 seconds

Command:

```bash
python3 kettle.py
```

You type (each line ends with Enter):

```
boil 3
quit
```

Output:

```text
Tea desk open. Commands: order NAME, list, serve, quit
> 3...
2...
1...
Whistle!
> Desk closed.
```

### A busy morning

Command:

```bash
python3 kettle.py
```

You type (each line ends with Enter):

```
order earl grey
order rooibos
order matcha
undo
serve
boil 2
serve
count
quit
```

Output:

```text
Tea desk open. Commands: order NAME, list, serve, quit
> Ordered earl grey.
> Ordered rooibos.
> Ordered matcha.
> Cancelled matcha.
> Serving earl grey.
> 2...
1...
Whistle!
> Serving rooibos.
> 0 orders waiting
> Desk closed.
```

## Edge cases

### Undo with nothing ordered

Command:

```bash
python3 kettle.py
```

You type (each line ends with Enter):

```
undo
quit
```

Output:

```text
Tea desk open. Commands: order NAME, list, serve, quit
> Nothing to undo.
> Desk closed.
```

### Boil for 0 seconds

Command:

```bash
python3 kettle.py
```

You type (each line ends with Enter):

```
boil 0
quit
```

Output:

```text
Tea desk open. Commands: order NAME, list, serve, quit
> Whistle!
> Desk closed.
```

### Blank lines are ignored

Command:

```bash
python3 kettle.py
```

You type (each line ends with Enter):

```

order mint

quit
```

Output:

```text
Tea desk open. Commands: order NAME, list, serve, quit
> > > Ordered mint.
> > Warning: 1 order was never served.
Desk closed.
```

### Closing with orders left

Command:

```bash
python3 kettle.py
```

You type (each line ends with Enter):

```
order mint
order chai
quit
```

Output:

```text
Tea desk open. Commands: order NAME, list, serve, quit
> Ordered mint.
> Ordered chai.
> Warning: 2 orders were never served.
Desk closed.
```

## Invalid input

### Boil for a word

Command:

```bash
python3 kettle.py
```

You type (each line ends with Enter):

```
boil abc
boil
quit
```

Output:

```text
Tea desk open. Commands: order NAME, list, serve, quit
> Boil for how many seconds?
> Boil for how many seconds?
> Desk closed.
```

### Boil for too long

Command:

```bash
python3 kettle.py
```

You type (each line ends with Enter):

```
boil 99
quit
```

Output:

```text
Tea desk open. Commands: order NAME, list, serve, quit
> That's too long! Max 10.
> Desk closed.
```

### Unknown commands and empty orders

Command:

```bash
python3 kettle.py
```

You type (each line ends with Enter):

```
dance
order
order   
quit
```

Output:

```text
Tea desk open. Commands: order NAME, list, serve, quit
> Unknown command: dance
> Order what?
> Order what?
> Desk closed.
```
