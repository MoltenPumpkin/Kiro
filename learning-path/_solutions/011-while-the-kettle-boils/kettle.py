"""
kettle.py: the Tea Desk's order loop.

Commands:
    order NAME    take an order
    list          show waiting orders
    serve         serve the oldest order
    undo          cancel the newest order
    count         how many orders are waiting
    boil N        count down N seconds (at most 10)
    quit          close the desk
"""

orders = []

print("Tea desk open. Commands: order NAME, list, serve, quit")

while True:
    line = input("> ").strip()
    words = line.split(" ", 1)
    command = words[0].lower()

    if command == "":
        continue

    if command == "quit":
        if len(orders) > 0:
            verb = "order was" if len(orders) == 1 else "orders were"
            print(f"Warning: {len(orders)} {verb} never served.")
        print("Desk closed.")
        break
    elif command == "order":
        if len(words) < 2 or words[1].strip() == "":
            print("Order what?")
            continue
        name = words[1].strip()
        orders.append(name)
        print(f"Ordered {name}.")
    elif command == "list":
        if len(orders) == 0:
            print("No orders waiting.")
        else:
            for i in range(len(orders)):
                print(f"{i + 1}. {orders[i]}")
    elif command == "serve":
        if len(orders) == 0:
            print("Nothing to serve.")
        else:
            print(f"Serving {orders.pop(0)}.")
    elif command == "undo":
        if len(orders) == 0:
            print("Nothing to undo.")
        else:
            print(f"Cancelled {orders.pop()}.")
    elif command == "count":
        word = "order" if len(orders) == 1 else "orders"
        print(f"{len(orders)} {word} waiting")
    elif command == "boil":
        if len(words) < 2 or not words[1].strip().isdigit():
            print("Boil for how many seconds?")
            continue
        n = int(words[1].strip())
        if n > 10:
            print("That's too long! Max 10.")
            continue
        while n > 0:
            print(f"{n}...")
            n -= 1
        print("Whistle!")
    else:
        print(f"Unknown command: {command}")
