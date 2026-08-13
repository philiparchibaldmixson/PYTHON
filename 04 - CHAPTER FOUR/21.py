year = int(input("Enter year: (e.g., 2008): "))
month = int(input("Enter month: 1-12: "))
day = int(input("Enter the day of the month: 1-31: "))

# January and February are counted as months 13 and 14 of the previous year
if month == 1 or month == 2:
    month += 12
    year -= 1

q = day
m = month
j = year // 100
k = year % 100

h = (q + int(26 * (m + 1) / 10) + k + k // 4 + j // 4 - 2 * j) % 7

days = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
print("Day of the week is", days[h])
