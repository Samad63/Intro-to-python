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
