# owl.py: the Oracle Owl judges your energy for the day.

hours = float(input("How many hours did you sleep? "))
cups = int(input("How many cups of coffee? "))

print(f"Hoo! {hours:.1f} hours of sleep and {cups} cups of coffee.")

if hours < 0 or hours > 24:
    print(f"The owl blinks. Nobody sleeps {hours:.1f} hours!")
elif cups < 0:
    print("The owl blinks. Negative coffee?")
else:
    energy = hours * 10 + cups * 5
    print(f"Energy score: {energy:.0f}")
    if energy >= 90:
        print("Verdict: legendary owl energy.")
    elif energy >= 70:
        print("Verdict: a fine, wise day ahead.")
    elif energy >= 50:
        print("Verdict: a sleepy owl. Nap at lunch?")
    else:
        print("Verdict: go back to the nest.")
    if cups > 4:
        print("The owl hoots: too much coffee! Try water.")
