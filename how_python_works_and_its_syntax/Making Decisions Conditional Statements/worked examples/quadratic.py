import cmath, math

def roots(a, b, c):
    d = b * b- 4 * a * c
    if d > 0:
        r = math.sqrt(d)
        return "real", (-b + r) / (2 * a), (-b- r) / (2 * a)
    elif d == 0:
        return "repeated",-b / (2 * a)
    r = cmath.sqrt(d)
    return "complex", (-b + r) / (2 * a), (-b- r) / (2 * a)
print(roots(1,-3, 2))
print(roots(1, 2, 1))
print(roots(1, 2, 5))