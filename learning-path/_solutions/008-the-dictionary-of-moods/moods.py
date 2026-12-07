# moods.py: the Dictionary of Moods.
#
# Turns today's mood into a face and some advice, then counts this week's moods.
# Keep the `week = [...]` line in this form: the checks change it.

faces = {
    "happy": "(^_^)",
    "sad": "(;_;)",
    "angry": "(>_<)",
    "sleepy": "(-_-) zzz",
    "excited": "\\(^o^)/",
}

advice = {
    "happy": "Write down what made today good.",
    "sad": "Be kind to yourself. Maybe call a friend.",
    "angry": "Ten deep breaths, then a walk.",
    "sleepy": "An early night tonight.",
    "excited": "Use the energy: start something new!",
}

week = ["happy", "sad", "happy", "sleepy", "excited", "happy", "angry"]

mood = input("How do you feel today? ").strip().lower()

if mood == "":
    print("Say how you feel next time!")
else:
    face = faces.get(mood, "(o_o)")
    print(f"{mood}: {face}")
    if mood in advice:
        print(advice[mood])
    else:
        print("A new feeling! Write it down.")

# Count how often each mood appears in the week.
counts = {}
for m in week:
    counts[m] = counts.get(m, 0) + 1

print("This week:")
for m in counts:
    print(f"  {m}: {counts[m]}")

# The most common mood (the first one, if there's a tie).
most = "none"
most_count = 0
for m in counts:
    if counts[m] > most_count:
        most = m
        most_count = counts[m]
print(f"Most common: {most}")
