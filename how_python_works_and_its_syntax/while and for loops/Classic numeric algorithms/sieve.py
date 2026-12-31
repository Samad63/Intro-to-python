def sieve(N):
    is_p = [True] * (N + 1)
    is_p[0] = is_p[1] = False
    p = 2
    while p * p <= N:
        if is_p[p]:
            for m in range(p * p, N + 1, p):
                is_p[m] = False
        p += 1
    return [i for i in range(N + 1) if is_p[i]]

print(sieve(50))
print(len(sieve(1_000_000)))