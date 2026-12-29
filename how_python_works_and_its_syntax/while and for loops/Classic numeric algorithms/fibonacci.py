a, b = 0, 1
fibs = []
while a < 200:
    fibs.append(a)
    a, b = b, a + b # simultaneous update
print(fibs)
print("ratio:", round(fibs[-1] / fibs[-2], 6))
print("golden ratio: ", round((1 + 5 ** 0.5) / 2, 6))