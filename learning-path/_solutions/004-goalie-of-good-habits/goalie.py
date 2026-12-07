# goalie.py: the Goalie calls how your habit did today.
habit = "push-ups"
goal = 20
done = 18

print("Habit:", habit)

if goal <= 0:
    print("[REF] Set a goal above zero first.")
elif done < 0:
    print("[REF] Done can't be negative.")
else:
    print(f"Done {done} of {goal}")
    left = goal - done
    if done == 0:
        print("[MISSED] Tomorrow is a new match.")
    elif done >= goal * 2:
        print("[HAT TRICK] You doubled your goal!")
    elif done >= goal:
        print("[GOAL] You hit your goal!")
    elif done >= goal * 0.8:
        print(f"[SAVE] So close! {left} to go.")
    else:
        print(f"[KEEP PLAYING] {left} to go.")
