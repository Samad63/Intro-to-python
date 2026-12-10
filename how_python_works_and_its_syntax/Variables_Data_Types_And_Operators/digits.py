n = 576
hundreds = n // 100
tens = (n // 10) % 10
units = n % 10
print(hundreds, tens, units)
print("Digit sum:", hundreds + tens + units)
print("Reversed:", units * 100 + tens * 10 + hundreds )