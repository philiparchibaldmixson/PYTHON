monthlySavingAmount = eval(input("Enter the monthly saving amount: "))

afterSixMonths = monthlySavingAmount * ((1 + 0.00417) ** 6 - 1) / 0.00417
print("After the sixth month, the account value is: ", afterSixMonths)