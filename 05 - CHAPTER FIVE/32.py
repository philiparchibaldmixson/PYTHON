amount = float(input("Enter the monthly savings amount: "))
annualRate = float(input("Enter the annual interest rate (e.g., 5 for 5%): "))
months = int(input("Enter the number of months: "))

monthlyRate = annualRate / 1200
balance = 0.0

for i in range(1, months + 1):
    balance = (balance + amount) * (1 + monthlyRate)

print(f"After {months} months, the account value is ${balance:.2f}")
