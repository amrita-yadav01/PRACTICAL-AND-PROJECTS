def bmi_calculator():
    height = float(input("Enter height (m): "))
    weight = float(input("Enter weight (kg): "))
    bmi = weight / (height ** 2)
    print(f"Your BMI is: {bmi:.2f}")
    
    if bmi < 18.5:
        print("Underweight ")
    elif 18.5 <= bmi < 25:
        print("Normal weight ")
    elif 25 <= bmi < 30:
        print("Overweight ")
    else:
        print("Obese ")

bmi_calculator()