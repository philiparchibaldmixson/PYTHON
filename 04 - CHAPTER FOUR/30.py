import time

currentTime = time.time()

totalSeconds = int(currentTime)

currentSecond = totalSeconds % 60

totalMinutes = totalSeconds // 60
currentMinute = totalMinutes % 60

totalHours = totalMinutes // 60
currentHour = totalHours % 24

timeZoneOffset = int(input("Enter the time zone offset to GMT: "))

currentHour = (currentHour + timeZoneOffset) % 24

# Convert to 12-hour clock
if currentHour == 0:
    hour12 = 12
    period = "AM"
elif currentHour < 12:
    hour12 = currentHour
    period = "AM"
elif currentHour == 12:
    hour12 = 12
    period = "PM"
else:
    hour12 = currentHour - 12
    period = "PM"

print(f"Current time is {hour12}:{currentMinute:02d}:{currentSecond:02d} {period}")
