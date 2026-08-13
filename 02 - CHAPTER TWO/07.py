minutes = eval(input("Enter the number of minutes: "))
days = minutes // (24 * 60)
years = days // 365
remainingDays = days % 365
print(f"{minutes} minutes is approximately {years} years and {remainingDays} days.")