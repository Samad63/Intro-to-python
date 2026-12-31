for hour in range(1, 3):
    for minute in (0, 15, 30, 45):
        print(f"{hour}:{minute:02d}", end=" ")
    print() # newline after each hour