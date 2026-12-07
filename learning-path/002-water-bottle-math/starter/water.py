# water.py: how much water is still to drink today?
#
# Keep these three lines in the form `name = number`: the checks change the
# numbers to try your program with other days.
goal_ml = 2000      # today's goal, in milliliters
drunk_ml = 750      # how much you've drunk so far
bottle_ml = 500     # how much one bottle holds

# TODO 1: how much is still to drink? Never below 0 (use max).
left_ml = 0

# TODO 2: how many FULL bottles is left_ml, and how many ml are left over?
full_bottles = 0
extra_ml = 0

# TODO 3: what percentage of the goal have you drunk? Round to 1 decimal place.
percent = 0

print("Goal:", goal_ml, "ml")
print("Drunk so far:", drunk_ml, "ml")
print("Still to drink:", left_ml, "ml")
print("That's", full_bottles, "full bottles and", extra_ml, "ml more.")
print("Progress:", percent, "%")
