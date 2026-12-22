age, income, is_student = 23, 15000, True
if 18 <= age <= 25 and (is_student or income < 150000):
    print("Eligible for your Scholarship")
day = "Sun"
if day in ("Sat", "Sun"):
    print("Weekend")
if not (0 <= age <= 120):
    print("Invalid age")