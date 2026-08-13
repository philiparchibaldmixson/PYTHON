weightInPounds = eval(input("Enter your weight in pounds: "))
heightInInches = eval(input("Enter your height in inches: "))
weightInKilograms = weightInPounds * 0.45359237
heightInMeters = heightInInches * 0.0254
bmi = weightInKilograms / (heightInMeters ** 2)
print("Your BMI is: ", bmi)