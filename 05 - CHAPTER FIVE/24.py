loanAmount = float(input("Loan Amount: "))
numberOfYears = int(input("Number of Years: "))
annualInterestRate = float(input("Annual Interest Rate: "))

monthlyInterestRate = annualInterestRate / 1200
numberOfPayments = numberOfYears * 12

monthlyPayment = loanAmount * monthlyInterestRate / (1 - (1 + monthlyInterestRate) ** (-numberOfPayments))
totalPayment = monthlyPayment * numberOfPayments

print(f"Monthly Payment: {monthlyPayment:.2f}")
print(f"Total Payment: {totalPayment:.2f}")
print(f"\n{'Payment#':<13}{'Interest':<13}{'Principal':<15}{'Balance'}")

balance = loanAmount
for i in range(1, numberOfPayments + 1):
    interest = monthlyInterestRate * balance
    principal = monthlyPayment - interest

    # Last payment adjustment
    if i == numberOfPayments:
        principal += balance - principal
        interest = monthlyPayment - principal if balance < monthlyPayment else interest

    balance = balance - principal
    if balance < 0:
        balance = 0

    print(f"{i:<13}{interest:<13.2f}{principal:<15.2f}{balance:.2f}")
