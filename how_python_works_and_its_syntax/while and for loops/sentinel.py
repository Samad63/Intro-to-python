total = count = 0
while True:
    entry = input("Marks (or 'q' to quit): ")
    if entry == "q": # sentinel
        break
    total += int(entry)
    count += 1
if count:
    print(f"{count} entries, average {total / count:.1f}")