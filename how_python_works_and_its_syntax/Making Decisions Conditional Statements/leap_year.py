for y in [1900, 2000, 2024, 2026, 2100]:
    if y % 400 == 0:
        leap = True
    elif y % 100 == 0:
        leap = False
    else:
        leap =  y % 4 == 0
    same = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
    print(y, leap, same)    