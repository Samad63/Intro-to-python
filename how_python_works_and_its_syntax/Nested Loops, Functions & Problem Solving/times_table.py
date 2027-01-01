N = 6
print("   |" + "".join(f"{j:4}" for j in range(1, N + 1)))
print("---+" + "-" * 4 * N)
for i in range(1, N + 1):
    row = f"{1:2} |"
    for j in range(1, N + 1):
        row += f"{i * j:4}"
    print(row)