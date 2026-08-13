# UML Diagram:
# -----------------------------------------
# Time
# -----------------------------------------
# - hour: int
# - minute: int
# - second: int
# -----------------------------------------
# + Time()
# + getHour(): int
# + getMinute(): int
# + getSecond(): int
# + setTime(elapseTime): None
# -----------------------------------------

import time

class Time:
    def __init__(self):
        self.setTime(int(time.time()))

    def getHour(self):
        return self.__hour

    def getMinute(self):
        return self.__minute

    def getSecond(self):
        return self.__second

    def setTime(self, elapseTime):
        totalSeconds  = elapseTime % 86400      # seconds elapsed in the current day
        self.__hour   = totalSeconds // 3600
        self.__minute = (totalSeconds % 3600) // 60
        self.__second = totalSeconds % 60


t = Time()
print(f"Current time is {t.getHour()}:{t.getMinute()}:{t.getSecond()}")

elapseTime = int(input("Enter the elapsed time: "))
t.setTime(elapseTime)
print(f"The hour:minute:second for the elapsed time is {t.getHour()}:{t.getMinute()}:{t.getSecond()}")
