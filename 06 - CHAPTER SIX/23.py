def convertMillis(millis):
    totalSeconds = millis // 1000
    seconds = totalSeconds % 60
    totalMinutes = totalSeconds // 60
    minutes = totalMinutes % 60
    hours = totalMinutes // 60
    return f"{hours}:{minutes}:{seconds}"


millis = int(input("Enter milliseconds: "))
print(convertMillis(millis))
