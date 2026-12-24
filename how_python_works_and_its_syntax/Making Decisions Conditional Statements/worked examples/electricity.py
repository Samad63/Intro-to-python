def bill(units):
    # total at slabs ends: 100->400, 200->950, 300->1650
    if units <= 100:
        amount = units * 4.0
    elif units <= 200:
        amount = 400 + (units - 100) * 5.5
    elif units <= 300:
         amount = 950 + (units - 200) * 7.0
    else:
        amount = 1650 + (units - 300) * 8.5
    return amount + 50 # fixed charge

for u in [80, 150, 250, 420]:
    print(f"{u:>4} units -> Rs {bill(u):8.2f}")
