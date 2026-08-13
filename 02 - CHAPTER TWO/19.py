investmentAmount = eval(input("Enter the initial investment amount: "))
annualInterestRate = eval(input("Enter the annual interest rate in percentage: "))
numberOfYears = eval(input("Enter the number of years: "))

futureInvestmentValue = investmentAmount * (1 + (annualInterestRate / 1200)) ** (numberOfYears *12)
print("Future value of the investment is:", futureInvestmentValue)