def triangle_type(a, b, c):
    if a + b <= c or b + c <= a or a + c <= b:
        return "Not a triangle"
    if a == b == c:
        return "Equilateral"
    if a == b or b == c or c == a:
        return "Isosceles"
    return "Scalene"

for sides in [(3, 3, 3), (5, 5 ,7), (3, 4, 5), (1, 2, 3)]:
    print(sides, triangle_type(*sides))