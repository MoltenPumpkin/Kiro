# run_diner.py: print a sample receipt using the functions in diner.py.
from diner import order_total, receipt_line, with_tip

order = {"pancakes": 2, "coffee": 2, "juice": 1}

print("FUNCTION JUNCTION DINER")
for item in order:
    print(receipt_line(item, order[item]))
total = order_total(order)
print(f"Total:          {total:>8.2f}")
print(f"With 15% tip:   {with_tip(total):>8.2f}")
