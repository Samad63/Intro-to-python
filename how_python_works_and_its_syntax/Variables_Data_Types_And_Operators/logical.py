age, has_id = 19, True
print(age >= 18 and has_id)
print(not has_id)
print(0 or "default") # returns operand
print("" and 1 / 0) # 1/0 never runs
n = 0
print(n != 0 and 10 / n > 1) # safe guard