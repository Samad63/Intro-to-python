principal = 500_000 # rupees
annual_rate = 8.5 # percent
months = 60

r = annual_rate / 12 / 100
factor = (1 + r) ** months
emi = principal * r * factor / (factor - 1)
total_interest = emi * months - principal

print(f"Monthly EMI: Rs {emi:,.2f}")
print(f"Total interest: Rs {total_interest:,.2f}")