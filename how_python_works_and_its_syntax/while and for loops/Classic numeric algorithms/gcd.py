def gcd(a, b):
    steps = 0
    while b != 0:
        a, b = b, a % b
        steps += 1
    return a, steps

print(gcd(252, 105))
print(gcd(1071, 462))
print(gcd(987, 610)) # consecutive Fibonacci = worst case
lcm = 252 * 105 // gcd(252, 105)[0]
print("lcm:", lcm)