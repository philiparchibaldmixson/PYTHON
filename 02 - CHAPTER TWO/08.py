amountOfWater = eval(input("Enter the amount of water in kilograms: "))
initialTemperature = eval(input("Enter the initial temperature in Celsius: "))
finalTemperature = eval(input("Enter the final temperature in Celsius: "))
energyRequired = amountOfWater * (finalTemperature - initialTemperature) * 4184
print("The energy required is", energyRequired, "joules")