finalAccountValue = eval(input("Enter the final account value: "))
annualInterestRate = eval(input("Enter the annual interest rate (in percentage): "))
years = eval(input("Enter the number of years: "))

initialInvestment = finalAccountValue / ((1 + (annualInterestRate / 100) / 12) ** (years * 12))
print("The initial investment is:", initialInvestment)