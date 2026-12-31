def newton_sqrt(a, tol=1e-12):
    x = a / 2 if a > 1 else 1.0 # initial guess
    k = 0
    while abs(x * x- a) > tol:
        x = (x + a / x) / 2 # average x and a/x
        k += 1
        print(f"iter {k}: {x:.12f}")
    return x
newton_sqrt(2)