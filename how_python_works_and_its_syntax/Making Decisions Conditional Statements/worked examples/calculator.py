def calculate(op, x, y):
    match op:
        case "+":
            return x + y
        case "-":
            return x - y
        case "*" | "x":
            return x * y
        case "/":
            if y == 0:
                return "Error: divison by zero"
            return x / y
        case _:
            return f"Unknown operator {op!r}"
for op, x, y in [("+", 7, 5), ("x", 7, 5), ("/", 7, 0), ("%", 7, 5)]:
    print(op, x, y, "->", calculate(op, x, y))
