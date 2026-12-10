weight_kg = 68
height_cm = 172
height_m = height_cm / 100
bmi = weight_kg / height_m ** 2
print("BMI:", round(bmi, 1))
print(f"BMI (formatted): {bmi:.2f}")
