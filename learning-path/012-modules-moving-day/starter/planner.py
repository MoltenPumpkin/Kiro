# planner.py: moving day planner. It works, but it's a tangle!
boxes = [["books", 18], ["kitchen", 12], ["clothes", 7], ["lamp", 3]]
van_capacity = 30

if len(boxes) == 0:
    print("No boxes to move.")
else:
    print("LABELS")
    n = 0
    for b in boxes:
        n = n + 1
        if b[1] > 15:
            print(f"Box {n}: {b[0].upper()} ({b[1]} kg) [HEAVY]")
        else:
            print(f"Box {n}: {b[0].upper()} ({b[1]} kg)")
    t = 0
    for b in boxes:
        t = t + b[1]
    print(f"Total: {t} kg")
    h = boxes[0]
    for b in boxes:
        if b[1] > h[1]:
            h = b
    print(f"Heaviest: {h[0]} ({h[1]} kg)")
    # Most important box, printed again as a label for the front door.
    n = 0
    for b in boxes:
        n = n + 1
        if b[0] == h[0]:
            if b[1] > 15:
                print(f"Front door: Box {n}: {b[0].upper()} ({b[1]} kg) [HEAVY]")
            else:
                print(f"Front door: Box {n}: {b[0].upper()} ({b[1]} kg)")
            break
    trips = []
    cur = []
    cur_w = 0
    for b in boxes:
        if b[1] > van_capacity:
            print(f"{b[0]} is too heavy for the van!")
            continue
        if cur_w + b[1] > van_capacity:
            trips.append(cur)
            cur = []
            cur_w = 0
        cur.append(b[0])
        cur_w = cur_w + b[1]
    if len(cur) > 0:
        trips.append(cur)
    print(f"Trips needed: {len(trips)}")
    i = 0
    while i < len(trips):
        names = ""
        for x in trips[i]:
            if names == "":
                names = x
            else:
                names = names + ", " + x
        print(f"Trip {i + 1}: {names}")
        i = i + 1
