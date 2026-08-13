import time

MONTH_NAMES = ["", "January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]

def isLeapYear(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def daysInMonth(month, year):
    days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return 29 if month == 2 and isLeapYear(year) else days[month]


totalSeconds = int(time.time())

second = totalSeconds % 60
totalMinutes = totalSeconds // 60
minute = totalMinutes % 60
totalHours = totalMinutes // 60
hour = totalHours % 24
totalDays = totalHours // 24

year = 1970
while True:
    daysInYear = 366 if isLeapYear(year) else 365
    if totalDays < daysInYear:
        break
    totalDays -= daysInYear
    year += 1

month = 1
while True:
    dim = daysInMonth(month, year)
    if totalDays < dim:
        break
    totalDays -= dim
    month += 1

day = totalDays + 1

print(f"Current date and time is {MONTH_NAMES[month]} {day}, {year} "
      f"{hour:02d}:{minute:02d}:{second:02d}")
