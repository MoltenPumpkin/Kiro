# Examples: 006 Snack Stack

Each case sets the starting `snacks` list, runs `snacks.py`, and types one new snack.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Popcorn on top

With these lines at the top of `snacks.py`:

```python
snacks = ['apple', 'crackers', 'cheese']
```

Command:

```bash
python3 snacks.py
```

You type (each line ends with Enter):

```
popcorn
```

Output:

```text
Snack stack: ['apple', 'crackers', 'cheese']
New snack? Added popcorn. Now: ['apple', 'crackers', 'cheese', 'popcorn']
Bottom snack: apple
Top snack: popcorn
Snacks in stack: 4
You eat the popcorn. Yum!
Left: ['apple', 'crackers', 'cheese']
Good news: there's still cheese.
```

### Starting from nothing

With these lines at the top of `snacks.py`:

```python
snacks = []
```

Command:

```bash
python3 snacks.py
```

You type (each line ends with Enter):

```
grapes
```

Output:

```text
Snack stack: []
New snack? Added grapes. Now: ['grapes']
Bottom snack: grapes
Top snack: grapes
Snacks in stack: 1
You eat the grapes. Yum!
Left: []
```

### Two of the same

With these lines at the top of `snacks.py`:

```python
snacks = ['nuts']
```

Command:

```bash
python3 snacks.py
```

You type (each line ends with Enter):

```
nuts
```

Output:

```text
Snack stack: ['nuts']
New snack? Added nuts. Now: ['nuts', 'nuts']
Bottom snack: nuts
Top snack: nuts
Snacks in stack: 2
You eat the nuts. Yum!
Left: ['nuts']
```

### A tall stack

With these lines at the top of `snacks.py`:

```python
snacks = ['rice cakes', 'dates', 'pretzels', 'mango', 'chocolate']
```

Command:

```bash
python3 snacks.py
```

You type (each line ends with Enter):

```
cheese
```

Output:

```text
Snack stack: ['rice cakes', 'dates', 'pretzels', 'mango', 'chocolate']
New snack? Added cheese. Now: ['rice cakes', 'dates', 'pretzels', 'mango', 'chocolate', 'cheese']
Bottom snack: rice cakes
Top snack: cheese
Snacks in stack: 6
You eat the cheese. Yum!
Left: ['rice cakes', 'dates', 'pretzels', 'mango', 'chocolate']
```

### Spaces around the name

With these lines at the top of `snacks.py`:

```python
snacks = ['apple']
```

Command:

```bash
python3 snacks.py
```

You type (each line ends with Enter):

```
   kiwi   
```

Output:

```text
Snack stack: ['apple']
New snack? Added kiwi. Now: ['apple', 'kiwi']
Bottom snack: apple
Top snack: kiwi
Snacks in stack: 2
You eat the kiwi. Yum!
Left: ['apple']
```

## Edge cases

### The cheese gets eaten

With these lines at the top of `snacks.py`:

```python
snacks = ['apple', 'cheese']
```

Command:

```bash
python3 snacks.py
```

You type (each line ends with Enter):

```

```

Output:

```text
Snack stack: ['apple', 'cheese']
New snack? A snack needs a name! Nothing added.
Bottom snack: apple
Top snack: cheese
Snacks in stack: 2
You eat the cheese. Yum!
Left: ['apple']
```

### One snack, nothing added

With these lines at the top of `snacks.py`:

```python
snacks = ['toast']
```

Command:

```bash
python3 snacks.py
```

You type (each line ends with Enter):

```

```

Output:

```text
Snack stack: ['toast']
New snack? A snack needs a name! Nothing added.
Bottom snack: toast
Top snack: toast
Snacks in stack: 1
You eat the toast. Yum!
Left: []
```

### Empty stack, nothing added

With these lines at the top of `snacks.py`:

```python
snacks = []
```

Command:

```bash
python3 snacks.py
```

You type (each line ends with Enter):

```

```

Output:

```text
Snack stack: []
New snack? A snack needs a name! Nothing added.
The stack is empty.
```

## Invalid input

### A blank snack name

With these lines at the top of `snacks.py`:

```python
snacks = ['apple', 'crackers', 'cheese']
```

Command:

```bash
python3 snacks.py
```

You type (each line ends with Enter):

```

```

Output:

```text
Snack stack: ['apple', 'crackers', 'cheese']
New snack? A snack needs a name! Nothing added.
Bottom snack: apple
Top snack: cheese
Snacks in stack: 3
You eat the cheese. Yum!
Left: ['apple', 'crackers']
```

### Only spaces

With these lines at the top of `snacks.py`:

```python
snacks = ['apple', 'crackers']
```

Command:

```bash
python3 snacks.py
```

You type (each line ends with Enter):

```
     
```

Output:

```text
Snack stack: ['apple', 'crackers']
New snack? A snack needs a name! Nothing added.
Bottom snack: apple
Top snack: crackers
Snacks in stack: 2
You eat the crackers. Yum!
Left: ['apple']
```
