''' Reading Several Values on one line '''

# user types 25 6 50
a, b, c = map(int, input("Three numbers: ").split())
print("Sum:", a + b + c)


# user types: Samad, CS, 9.2
# name, branch, cgpa = [x.strip() for x in input().split(",")]
# print(name, branch, float(cgpa) + 0.1)