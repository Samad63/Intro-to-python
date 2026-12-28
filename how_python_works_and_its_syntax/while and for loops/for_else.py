def first_negative(values):
    for i, v in enumerate(values):
        if v < 0:
            print("first negative at index", i)
            break
    else:
        print("no negative found")

first_negative([4, 7, -2, 9])
first_negative([4, 7, 2])