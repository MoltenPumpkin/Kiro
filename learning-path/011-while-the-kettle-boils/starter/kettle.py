"""
kettle.py: the Tea Desk's order loop.

Commands:
    order NAME    take an order
    list          show waiting orders
    serve         serve the oldest order
    quit          close the desk
"""

orders = []

print("Tea desk open. Commands: order NAME, list, serve, quit")

while True:
    line = input("> ").strip()
    words = line.split(" ", 1)      # "order green tea" -> ["order", "green tea"]
    command = words[0].lower()

    if command == "":
        continue                    # an empty line: just ask again

    if command == "quit":
        # TODO 4: warn about orders that were never served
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
    # TODO 1: undo
    # TODO 2: count
    # TODO 3: boil N
    else:
        print(f"Unknown command: {command}")
