# Bug 1: forgot the update
i = 0
while i < 10:
    print(i) # prints 0 forever


# Bug 2: update moves the wrong way
i = 10
while i > 0:
    i += 1


# Bug 3: float never hits the target exactly
x = 0.0
while x != 1.0:
    x += 0.1