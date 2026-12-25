''' Three solutions -- from manual to idiomatic '''

# v1_nested.py

a, b, c = 13, 45, 25
if a >= b:
    if a >= c:
        big = a
    else:
        big = c
else:
    if b >= c:
        big = b
    else:
        big = c
print(big)


# v2_running_max.py

a, b, c = 13, 45, 25
big = a
if b > big:
    big = b
if c > big:
    big = c
print(big)

# v3_builtin.py

a, b, c = 13, 45, 25
print(max(a, b, c))