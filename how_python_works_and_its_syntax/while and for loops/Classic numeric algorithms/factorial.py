def factorial(n):
    result = 1 # identity for*
    for k in range(2,n+ 1):
        result *= k
    return result

for n in [0, 5, 10,20]:
    print(f"{n}! = {factorial(n)}")
print(len(str(factorial(100))), "digitsin 100!")
import math
print(factorial(30) == math.factorial(30))