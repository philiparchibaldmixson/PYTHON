def isLeapYear(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def daysInMonth(month, year):
    days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return 29 if month == 2 and isLeapYear(year) else days[month]

def getStartDay(month, year):
    # Zeller's congruence: Jan and Feb are months 13, 14 of previous year
    if month < 3:
        month += 12
        year -= 1
    k = year % 100
    j = year // 100
    h = (1 + (13 * (month + 1)) // 5 + k + k // 4 + j // 4 - 2 * j) % 7
    # h: 0=Sat,1=Sun,2=Mon,3=Tue,4=Wed,5=Thu,6=Fri -> convert to Sun=0
    return (h + 6) % 7

def printMonth(month, year):
    MONTH_NAMES = ["", "January", "February", "March", "April", "May", "June",
                   "July", "August", "September", "October", "November", "December"]
    print(f"      {MONTH_NAMES[month]} {year}")
    print(" Sun Mon Tue Wed Thu Fri Sat")

    startDay = getStartDay(month, year)
    numDays  = daysInMonth(month, year)

    print("    " * startDay, end="")
    for day in range(1, numDays + 1):
        print(f"{day:4}", end="")
        if (startDay + day) % 7 == 0:
            print()
    print()


year  = int(input("Enter full year (e.g., 2012): "))
month = int(input("Enter month as a number between 1 and 12: "))
printMonth(month, year)
