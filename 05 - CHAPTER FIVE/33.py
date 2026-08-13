amount = float(input("Enter the initial deposit amount: "))
annualYield = float(input("Enter annual percentage yield: "))
months = int(input("Enter maturity period (number of months): "))

monthlyRate = annualYield / 1200

print(f"{'Month':<10}{'CD Value'}")
for i in range(1, months + 1):
    amount = amount + amount * monthlyRate
    print(f"{i:<10}{amount:.2f}")
