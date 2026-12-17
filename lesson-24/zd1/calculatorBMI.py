#!/usr/bin/python3

def bmi_category(bmi):
    if bmi < 18.5:
        return "underweight"
    elif bmi < 25:
        return "normal weight"
    elif bmi < 30:
        return "overweight"
    else:
        return "obesity"
"""
try:
    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in cm: ")) / 100
except ValueError:
    print("Invalid input. Use numbers only")
else:
    if height == 0:
        print("Height can not be zero")
    else:
        bmi = weight / (height ** 2)
        print(f"Your BMI is {bmi}")

        print(bmi_category(bmi))
"""
"""
print(bmi_category(18.5))
print(bmi_category(25.0))
print(bmi_category(30.0))
"""

bmi_test_values = [17, 18.5, 22, 25, 27, 30, 35]

for bmi in bmi_test_values:
    print(bmi, bmi_category(bmi))

