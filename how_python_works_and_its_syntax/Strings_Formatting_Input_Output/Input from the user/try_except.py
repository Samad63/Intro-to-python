text = input("Enter price: ")
try:
    price = float(text)
    print("With GST:", round(price * 1.18, 2))
except ValueError:
    print(f"'{text}' is not a number")


text = input("Enter price:")
try:
    price = float(text)
    print("With GST: ", round(price * 1.18, 2))
except ValueError:
    print(f"'{text}' is not a number")