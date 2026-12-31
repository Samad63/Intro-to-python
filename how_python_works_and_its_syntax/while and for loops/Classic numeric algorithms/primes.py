def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n: # d <= sqrt(n)
        if n % d == 0:
            return False
        d += 1
    return True

primes = [n for n in range(2, 60) if is_prime(n)]
print(primes)
print(sum(1 for n in range(1000) if is_prime(n)), " primes below 1000")