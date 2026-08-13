rates = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]

brackets = [
    [8350, 33950, 82250, 171550, 372950],   # Single filer
    [16700, 67900, 137050, 208850, 372950], # Married jointly
    [8350, 33950, 68525, 104425, 186475],   # Married separately
    [11950, 45500, 117450, 190200, 372950], # Head of household
]


def computeTax(income, status):
    bracket = brackets[status]
    tax = 0.0
    prev = 0
    for i in range(len(bracket)):
        if income <= bracket[i]:
            tax += (income - prev) * rates[i]
            return tax
        tax += (bracket[i] - prev) * rates[i]
        prev = bracket[i]
    # income exceeds the last bracket
    tax += (income - prev) * rates[-1]
    return tax


print("(0) Single filer")
print("(1) Married jointly")
print("(2) Married separately")
print("(3) Head of household")
status = int(input("Enter your filing status: "))
income = float(input("Enter your taxable income: "))

print(f"Tax is ${computeTax(income, status):.2f}")
