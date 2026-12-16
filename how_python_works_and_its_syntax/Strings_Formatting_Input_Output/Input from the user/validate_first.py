text = input("Enter age: ").strip()
if text.isdigit():
    age = int(text)
    print("Valid age:", age)
else:
    print("Please enter digits only")