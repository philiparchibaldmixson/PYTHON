loanAmount = float(input("Loan Amount: "))
numberOfYears = int(input("Number of Years: "))

numberOfPayments = numberOfYears * 12

print(f"{'Interest Rate':<17}{'Monthly Payment':<19}{'Total Payment'}")

annualInterestRate = 5.0
while annualInterestRate <= 8.0 + 1e-9:
    monthlyInterestRate = annualInterestRate / 1200
    monthlyPayment = loanAmount * monthlyInterestRate / (1 - (1 + monthlyInterestRate) ** (-numberOfPayments))
    totalPayment = monthlyPayment * numberOfPayments

    print(f"{annualInterestRate:.3f}%{'':<11}{monthlyPayment:<19.2f}{totalPayment:.2f}")

    annualInterestRate += 0.125
