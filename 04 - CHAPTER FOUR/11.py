month = int(input("Enter the month (1-12): "))
year = int(input("Enter the year: "))

month_names = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]

# Determine if it's a leap year
isLeapYear = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

if month in [1, 3, 5, 7, 8, 10, 12]:
    days = 31
elif month in [4, 6, 9, 11]:
    days = 30
elif month == 2:
    days = 29 if isLeapYear else 28

print(month_names[month - 1], year, "has", days, "days")
