"""planner.py: print box labels and van trips for moving day."""

from helpers import box_label, heaviest, plan_trips, total_weight

boxes = [["books", 18], ["kitchen", 12], ["clothes", 7], ["lamp", 3]]
van_capacity = 30


def main():
    if len(boxes) == 0:
        print("No boxes to move.")
        return

    print("LABELS")
    for i in range(len(boxes)):
        print(box_label(i + 1, boxes[i][0], boxes[i][1]))

    print(f"Total: {total_weight(boxes)} kg")
    top = heaviest(boxes)
    print(f"Heaviest: {top[0]} ({top[1]} kg)")
    print(f"Front door: {box_label(boxes.index(top) + 1, top[0], top[1])}")

    for box in boxes:
        if box[1] > van_capacity:
            print(f"{box[0]} is too heavy for the van!")
    trips = plan_trips(boxes, van_capacity)
    print(f"Trips needed: {len(trips)}")
    for i in range(len(trips)):
        print(f"Trip {i + 1}: {', '.join(trips[i])}")


if __name__ == "__main__":
    main()
