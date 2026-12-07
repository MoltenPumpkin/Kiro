# bakery.py: the weekly cookie report of the Loop-de-Loop Bakery.
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
batches = [12, 30, 0, 24, 18, 36, 6]

if len(days) != len(batches):
    print(f"Every day needs a batch count ({len(days)} days, {len(batches)} counts).")
else:
    print("Cookie report")
    total = 0
    counted = 0
    days_off = 0
    busiest_day = ""
    busiest_count = -1
    for i in range(len(days)):
        day = days[i]
        count = batches[i]
        if count < 0:
            print(f"{day}: {count} cookies?! Skipped.")
            continue
        print(f"{day}: {count} cookies")
        total += count
        counted += 1
        if count == 0:
            days_off += 1
        if count > busiest_count:
            busiest_day = day
            busiest_count = count

    if total == 0:
        print("No baking this week.")
    else:
        print(f"Total: {total} cookies")
        print(f"Average: {total / counted:.1f} per day")
        print(f"Busiest day: {busiest_day} ({busiest_count})")
    print(f"Days off: {days_off}")
