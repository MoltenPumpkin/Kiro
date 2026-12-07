# badge.py: print a crew badge for Nebula Station.
#
# Keep these lines in the form `name = value`: the checks change the values
# to print badges for other crew members.
name = "  ada lovelace "
role = "navigator"
crew_id = 42
oxygen = 0.875

# TODO 1: "Name:   " + the name stripped, in CAPITALS, at most 20 characters
name_line = "Name:   ?"

# TODO 2: "Role:   " + the role stripped, in Title Case
role_line = "Role:   ?"

# TODO 3: "ID:     #" + the ID padded with zeros to 4 digits (42 -> 0042)
id_line = "ID:     #?"

# TODO 4: "Oxygen: " + oxygen as a percentage with 1 decimal place (87.5%)
oxygen_line = "Oxygen: ?"

# TODO 5: "Call sign: " + first 3 letters of the cleaned name + "-" + the ID
call_sign_line = "Call sign: ?"

# The badge itself. These lines are done: each puts your text between borders,
# padded with spaces to 28 characters.
print("+" + "-" * 30 + "+")
print(f"| {'NEBULA STATION CREW BADGE':<28} |")
print(f"| {name_line:<28} |")
print(f"| {role_line:<28} |")
print(f"| {id_line:<28} |")
print(f"| {oxygen_line:<28} |")
print(f"| {call_sign_line:<28} |")
print("+" + "-" * 30 + "+")
