full_name = " abdus GUDDU samad "
roll = "ee26b014"
parts = full_name.split()
first, last = parts[0].title(), parts[-1].title()
username = (first[0] + last).lower() + roll[-3:]
email = f"{roll.upper()}@iitdh.ac.in"
initials = ".".join(p[0].upper() for p in parts) + "."
print(first, last)
print(username, email, initials)