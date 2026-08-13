todayWeekDay = int(input("Enter today's date (0-6): "))
futureWeekDay = int(input("Enter a future date (1-365): "))

if futureWeekDay < 1 or futureWeekDay > 365:
    print("Invalid future date. Please enter a number between 1 and 365.")
elif todayWeekDay < 0 or todayWeekDay > 6:
    print("Invalid today's date. Please enter a number between 0 and 6.")
else:
    if todayWeekDay == 0:
        print("Today is Sunday", end="")
    elif todayWeekDay == 1:
        print("Today is Monday", end="")
    elif todayWeekDay == 2:
        print("Today is Tuesday", end="")
    elif todayWeekDay == 3:
        print("Today is Wednesday", end="")
    elif todayWeekDay == 4:
        print("Today is Thursday", end="")
    elif todayWeekDay == 5:
        print("Today is Friday", end="")
    elif todayWeekDay == 6:
        print("Today is Saturday", end="")

guess = futureWeekDay % 7
futureDay = (todayWeekDay + guess) % 7

if futureDay == 0:
    print(" and the future day is Sunday.")
elif futureDay == 1:
    print(" and the future day is Monday.")
elif futureDay == 2:
    print(" and the future day is Tuesday.")
elif futureDay == 3:
    print(" and the future day is Wednesday.")
elif futureDay == 4:
    print(" and the future day is Thursday.")
elif futureDay == 5:
    print(" and the future day is Friday.")
elif futureDay == 6:
    print(" and the future day is Saturday.")
    

