employeesName = input("Enter employee's name: ")
numberOfHoursWorked = float(input("Enter number of hours worked in a week: "))
hourlyPayRate = float(input("Enter hourly pay rate: "))
federalTaxWithholdingRate = float(input("Enter federal tax withholding rate (as a decimal): "))
stateTaxWithholdingRate = float(input("Enter state tax withholding rate (as a decimal): "))

grossPay = numberOfHoursWorked * hourlyPayRate
federalWithholding = grossPay * federalTaxWithholdingRate
stateWithholding = grossPay * stateTaxWithholdingRate
totalDeduction = federalWithholding + stateWithholding
netPay = grossPay - totalDeduction

print("Employee Name:", employeesName)
print("Hours Worked:", numberOfHoursWorked)
print("Pay Rate:", hourlyPayRate)
print("Gross Pay:", grossPay)
print("Deductions:")
print("\tFederal Withholding (", federalTaxWithholdingRate * 100, "%):", federalWithholding)
print("\tState Withholding (", stateTaxWithholdingRate * 100, "%):", stateWithholding)
print("\tTotal Deduction:", totalDeduction)
print("Net Pay:", netPay)