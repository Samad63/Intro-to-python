pin = "580011"
print(pin.isdigit() and len(pin) == 6)
roll = "EE26B014"
print(roll.isalnum(), roll[:2].isalpha())
print("12.5".isdigit()) # '.' is not a digit
print("".isdigit()) # empty-> False