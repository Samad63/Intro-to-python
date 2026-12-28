def digit_info(n):
    original, total, rev = n, 0, 0
    while n > 0:
        d = n % 10 # last digit
        total += d
        rev = rev * 10 + d
        n //= 10 # drop last digit
    return total, rev, rev == original

for n in [1234, 12321, 9007]:
    print(n, digit_info(n))