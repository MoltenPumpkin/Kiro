# water.py: how much water is still to drink today?
goal_ml = 2000      # today's goal, in milliliters
drunk_ml = 750      # how much you've drunk so far
bottle_ml = 500     # how much one bottle holds

left_ml = max(0, goal_ml - drunk_ml)

full_bottles = left_ml // bottle_ml
extra_ml = left_ml % bottle_ml

percent = round(drunk_ml / goal_ml * 100, 1)

print("Goal:", goal_ml, "ml")
print("Drunk so far:", drunk_ml, "ml")
print("Still to drink:", left_ml, "ml")
print("That's", full_bottles, "full bottles and", extra_ml, "ml more.")
print("Progress:", percent, "%")
