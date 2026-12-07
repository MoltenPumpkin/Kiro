# snacks.py: a stack of snacks. New snacks go on top; you eat from the top.
snacks = ["apple", "crackers", "cheese"]

print(f"Snack stack: {snacks}")

new = input("New snack? ").strip()
if new == "":
    print("A snack needs a name! Nothing added.")
else:
    snacks.append(new)
    print(f"Added {new}. Now: {snacks}")

if len(snacks) == 0:
    print("The stack is empty.")
else:
    print(f"Bottom snack: {snacks[0]}")
    print(f"Top snack: {snacks[-1]}")
    print(f"Snacks in stack: {len(snacks)}")
    eaten = snacks.pop()
    print(f"You eat the {eaten}. Yum!")
    print(f"Left: {snacks}")

if "cheese" in snacks:
    print("Good news: there's still cheese.")
