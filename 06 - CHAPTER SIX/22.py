import time

DAYS_IN_MONTH = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

def isLeapYear(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def daysInMonth(month, year):
    if month == 2 and isLeapYear(year):
        return 29
    return DAYS_IN_MONTH[month]


currentTime = time.time()  # seconds since epoch (Jan 1, 1970)
totalSeconds = int(currentTime)

# Time components
second = totalSeconds % 60
totalMinutes = totalSeconds // 60
minute = totalMinutes % 60
totalHours = totalMinutes // 60
hour = totalHours % 24
totalDays = totalHours // 24  # days since Jan 1, 1970

# Calculate year
year = 1970
while True:
    daysInYear = 366 if isLeapYear(year) else 365
    if totalDays < daysInYear:
        break
    totalDays -= daysInYear
    year += 1

# Calculate month and day
month = 1
while True:
    dim = daysInMonth(month, year)
    if totalDays < dim:
        break
    totalDays -= dim
    month += 1

day = totalDays + 1

MONTH_NAMES = ["", "January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]

print(f"Current date and time: {MONTH_NAMES[month]} {day}, {year}  "
      f"{hour:02d}:{minute:02d}:{second:02d} UTC")
