def collatz_steps(n):
    steps, peak = 0, n
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        peak = max(peak, n)
        steps += 1
    return steps, peak

for start in [6, 7, 27, 97]:
    print(start, collatz_steps(start))