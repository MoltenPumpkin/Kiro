# goalie.py: the Goalie calls how your habit did today.
#
# Keep these lines in the form `name = value`: the checks change them.
habit = "push-ups"
goal = 20
done = 18

print("Habit:", habit)
print(f"Done {done} of {goal}")

left = goal - done

if done == 0:
    print("[MISSED] Tomorrow is a new match.")
elif done >= goal:
    print("[GOAL] You hit your goal!")
else:
    print(f"[KEEP PLAYING] {left} to go.")

# TODO 1: a SAVE call when done is at least 80% of the goal (but below it)
# TODO 2: a HAT TRICK call when done is at least double the goal
# TODO 3: REF calls for a goal of 0 or less, or a negative done
