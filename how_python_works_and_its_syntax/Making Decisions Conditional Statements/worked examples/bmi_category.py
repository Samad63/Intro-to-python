def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    return "Obese"

for w, h in [(50, 1.75), (68, 1.72), (82, 1.70), (95, 1.65)]:
    bmi = w / h ** 2
    print(f"{w} kg, {h} m-> {bmi:.1f} {bmi_category(bmi)}")