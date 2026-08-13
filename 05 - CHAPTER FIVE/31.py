year = int(input("Enter the year: "))
startDay = int(input("Enter the first day of the year (0=Sunday, ..., 6=Saturday): "))

isLeapYear = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

daysInMonth = [31, 29 if isLeapYear else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

monthNames = ["January", "February", "March", "April", "May", "June",
              "July", "August", "September", "October", "November", "December"]

currentDay = startDay  # Tracks absolute day position; % 7 gives 0=Sun ... 6=Sat

for month in range(12):
    print(f"\n{monthNames[month]} {year}")
    print(" Sun Mon Tue Wed Thu Fri Sat")

    # Leading blank cells before the first day
    for i in range(currentDay % 7):
        print("    ", end="")

    for day in range(1, daysInMonth[month] + 1):
        print(f"{day:3} ", end="")
        currentDay += 1
        if currentDay % 7 == 0:
            print()

    if currentDay % 7 != 0:
        print()
