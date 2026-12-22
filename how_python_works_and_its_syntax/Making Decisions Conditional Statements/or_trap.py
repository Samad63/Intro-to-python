x = 7
if x == 1 or 2: # always true!
    print("trap: 2 is truthy")

if x in (1, 2):
    print("never printed")