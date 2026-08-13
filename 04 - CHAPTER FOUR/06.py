weightInPounds = float(input("Enter your weight in pounds: "))
feet = int(input("Enter your height (feet): "))
inches = int(input("Enter your height (inches): "))
bmi = (weightInPounds * 703) / ((feet * 12 + inches) ** 2)
print("Your BMI is:", bmi)

if bmi < 18.5:
    print("You are underweight.")
elif bmi < 25:
    print("You are normal weight.")
elif bmi < 30:
    print("You are overweight.")
else:
    print("You are obese.")