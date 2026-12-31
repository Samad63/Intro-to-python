# Goal: sum1..10
total = 0
for i in range(10): # 0..9--wrong!
    total += i
print(total)
total = 0
for i in range(1, 11): # 1..10--right
    total+=i
print(total)