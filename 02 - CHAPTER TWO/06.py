integer = eval(input("Enter an integer between 0 and 1000: "))
sumOfDigits = (integer // 100) + (integer // 10 % 10) + (integer % 10)
print("The sum of the digits is", sumOfDigits)