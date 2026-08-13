def futureInvestmentValue(investmentAmount, monthlyInterestRate, years):
    return investmentAmount * (1 + monthlyInterestRate) ** (years * 12)


amount = float(input("The amount invested: "))
annual_rate = float(input("Annual interest rate: "))
monthly_rate = annual_rate / 100 / 12

print(f"{'Years':<10} {'Future Value':>12}")
print("-" * 22)
for year in range(1, 31):
    fv = futureInvestmentValue(amount, monthly_rate, year)
    print(f"{year:<10} {fv:>12.2f}")
