def grade(m):
    if m >= 90: return "A"
    if m >= 75: return "B"
    if m >= 60: return "C"
    if m >= 40: return "D"
    return "F"
tests = {39: "F", 40: "D", 59: "D", 60: "C",
         74: "C", 75: "B", 89: "B", 90: "A"}
for m, expected in tests.items():
    assert grade(m) == expected, m
print("All", len(tests), "boundary tests passed")   
 