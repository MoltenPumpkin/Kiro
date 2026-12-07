# badge.py: print a crew badge for Nebula Station.
name = "  ada lovelace "
role = "navigator"
crew_id = 42
oxygen = 0.875

clean_name = name.strip().upper()
name_line = f"Name:   {clean_name[:20]}"
role_line = f"Role:   {role.strip().title()}"
id_line = f"ID:     #{crew_id:04d}"
oxygen_line = f"Oxygen: {oxygen:.1%}"
call_sign_line = "Call sign: " + clean_name[:3] + "-" + str(crew_id)

print("+" + "-" * 30 + "+")
print(f"| {'NEBULA STATION CREW BADGE':<28} |")
print(f"| {name_line:<28} |")
print(f"| {role_line:<28} |")
print(f"| {id_line:<28} |")
print(f"| {oxygen_line:<28} |")
print(f"| {call_sign_line:<28} |")
print("+" + "-" * 30 + "+")
