def is_armstrong(n):
    k = len(str(n))
    total, m = 0, n
    while m > 0:
        total += (m % 10) ** k
        m //= 10
        return total == n

found = []
for n in range(1, 10000):
    if is_armstrong(n):
        found.append(n)
print(found)
