while True:
    text = input("Enter age (1-120): ").strip()
    if not text.isdigit():
        print(" Digits only, please.")
    continue
    age = int(text)
    if 1 <= age <= 120:
        break
    print(" Out of range.")
print("Accepted age:", age)