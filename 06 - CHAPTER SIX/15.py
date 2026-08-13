def computeTax(status, taxableIncome):
    if status == 0:  # Single
        if taxableIncome <= 8350:
            tax = taxableIncome * 0.10
        elif taxableIncome <= 33950:
            tax = 835 + (taxableIncome - 8350) * 0.15
        elif taxableIncome <= 82250:
            tax = 4675 + (taxableIncome - 33950) * 0.25
        elif taxableIncome <= 171550:
            tax = 16750 + (taxableIncome - 82250) * 0.28
        elif taxableIncome <= 372950:
            tax = 41754 + (taxableIncome - 171550) * 0.33
        else:
            tax = 108216 + (taxableIncome - 372950) * 0.35
    elif status == 1:  # Married Filing Jointly
        if taxableIncome <= 16700:
            tax = taxableIncome * 0.10
        elif taxableIncome <= 67900:
            tax = 1670 + (taxableIncome - 16700) * 0.15
        elif taxableIncome <= 137050:
            tax = 9350 + (taxableIncome - 67900) * 0.25
        elif taxableIncome <= 208850:
            tax = 26637.5 + (taxableIncome - 137050) * 0.28
        elif taxableIncome <= 372950:
            tax = 46741.5 + (taxableIncome - 208850) * 0.33
        else:
            tax = 100894.5 + (taxableIncome - 372950) * 0.35
    elif status == 2:  # Married Filing Separately
        if taxableIncome <= 8350:
            tax = taxableIncome * 0.10
        elif taxableIncome <= 33950:
            tax = 835 + (taxableIncome - 8350) * 0.15
        elif taxableIncome <= 68525:
            tax = 4675 + (taxableIncome - 33950) * 0.25
        elif taxableIncome <= 104425:
            tax = 13318.75 + (taxableIncome - 68525) * 0.28
        elif taxableIncome <= 186475:
            tax = 23370.75 + (taxableIncome - 104425) * 0.33
        else:
            tax = 50447.25 + (taxableIncome - 186475) * 0.35
    else:  # Head of Household (status == 3)
        if taxableIncome <= 11950:
            tax = taxableIncome * 0.10
        elif taxableIncome <= 45500:
            tax = 1195 + (taxableIncome - 11950) * 0.15
        elif taxableIncome <= 117450:
            tax = 6227.5 + (taxableIncome - 45500) * 0.25
        elif taxableIncome <= 190200:
            tax = 24215 + (taxableIncome - 117450) * 0.28
        elif taxableIncome <= 372950:
            tax = 44585 + (taxableIncome - 190200) * 0.33
        else:
            tax = 104892.5 + (taxableIncome - 372950) * 0.35
    return round(tax)


print(f"{'Taxable':<9} {'Single':<9} {'Married':<9} {'Married':<10} {'Head of'}")
print(f"{'Income':<9} {'':<9} {'Joint':<9} {'Separate':<10} {'a House'}")
print("-" * 50)
for income in range(50000, 60001, 50):
    s  = computeTax(0, income)
    mj = computeTax(1, income)
    ms = computeTax(2, income)
    hh = computeTax(3, income)
    print(f"{income:<9} {s:<9} {mj:<9} {ms:<10} {hh}")
