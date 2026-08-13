year = int(input("Enter the year: "))
startDay = int(input("Enter the first day of the year (0 = Sunday, 1 = Monday, ..., 6 = Saturday): "))

isLeapYear = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

daysInMonth = [31, 29 if isLeapYear else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

monthNames = ["January", "February", "March", "April", "May", "June",
              "July", "August", "September", "October", "November", "December"]

dayNames = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

currentDay = startDay
for i in range(12):
    print(f"{monthNames[i]} 1, {year} is {dayNames[currentDay]}")
    currentDay = (currentDay + daysInMonth[i]) % 7
