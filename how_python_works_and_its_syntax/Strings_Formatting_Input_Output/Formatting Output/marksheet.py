''' Formatting a Report Table '''


header = f"{'Subject':<14}{'marks':>6}{'Grade':>7}"
print(header)
print("-" * len(header))
print(f"{'Mathemetics':<14}{92:>6}{'A+':>7}")
print(f"{'Physics':<14}{87:>6}{'A':>7}")
print(f"{'Programming':<14}{76:>6}{'B+':>7}")
print("-" * len(header))
print(f"{'Average':<14}{(92+87+76)/3:>8.1f}")