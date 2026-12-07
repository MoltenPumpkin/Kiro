# Examples: 063 Ref and v-model Pet Shop

Each case mounts your `PetForm.vue` and types into it. `fill` types into a box (replacing what was there), `select` picks an option, `check` ticks a checkbox, and `value` reads what a box holds now.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### The empty form

Steps, and what each check found:

```text
mount src/components/PetForm.vue
text .preview-name   ->   "Your pet"
text .preview-species   ->   "dog"
text .preview-age   ->   "Age unknown"
count .badge   ->   0
attr #adopt disabled   ->   ""
text .total   ->   "No pets adopted yet."
```

### A live preview

Steps, and what each check found:

```text
mount src/components/PetForm.vue
fill #name Rex
text .preview-name   ->   "Rex"
select #species cat
text .preview-species   ->   "cat"
fill #age 3
text .preview-age   ->   "3 years old"
check #vaccinated true
text .badge   ->   "Vaccinated"
attr #adopt disabled   ->   null
```

### One year old

Steps, and what each check found:

```text
mount src/components/PetForm.vue
fill #age 1
text .preview-age   ->   "1 year old"
```

### Adopting a pet

Steps, and what each check found:

```text
mount src/components/PetForm.vue
fill #name Rex
fill #age 1
click #adopt
texts .adopted li   ->   ["Rex the dog"]
text .total   ->   "1 pet adopted"
value #name   ->   ""
value #species   ->   "dog"
value #age   ->   ""
text .preview-name   ->   "Your pet"
```

### Two adoptions

Steps, and what each check found:

```text
mount src/components/PetForm.vue
fill #name Rex
click #adopt
fill #name Mittens
select #species cat
check #vaccinated true
click #adopt
texts .adopted li   ->   ["Rex the dog", "Mittens the cat"]
text .total   ->   "2 pets adopted"
value #vaccinated   ->   false
```

## Edge cases

### Spaces around the name

Steps, and what each check found:

```text
mount src/components/PetForm.vue
fill #name   Bun  
select #species rabbit
click #adopt
texts .adopted li   ->   ["Bun the rabbit"]
```

### Age zero

Steps, and what each check found:

```text
mount src/components/PetForm.vue
fill #age 0
text .preview-age   ->   "0 years old"
count .error   ->   0
```

### Clearing the age again

Steps, and what each check found:

```text
mount src/components/PetForm.vue
fill #age 4
fill #age 
text .preview-age   ->   "Age unknown"
```

## Invalid input

### A name of only spaces

Steps, and what each check found:

```text
mount src/components/PetForm.vue
fill #name    
text .preview-name   ->   "Your pet"
attr #adopt disabled   ->   ""
click #adopt
text .total   ->   "No pets adopted yet."
```

### A negative age

Steps, and what each check found:

```text
mount src/components/PetForm.vue
fill #name Rex
fill #age -2
text .error   ->   "Age can't be negative."
attr #adopt disabled   ->   ""
```

### Fixing the age

Steps, and what each check found:

```text
mount src/components/PetForm.vue
fill #name Rex
fill #age -2
fill #age 2
count .error   ->   0
attr #adopt disabled   ->   null
```
