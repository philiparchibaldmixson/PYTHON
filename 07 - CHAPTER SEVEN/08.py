# UML Diagram:
# -----------------------------------------
# StopWatch
# -----------------------------------------
# - startTime: float
# - endTime: float
# -----------------------------------------
# + StopWatch()
# + getStartTime(): float
# + getEndTime(): float
# + start(): None
# + stop(): None
# + getElapsedTime(): float
# -----------------------------------------

import time

class StopWatch:
    def __init__(self):
        self.__startTime = time.time()
        self.__endTime   = self.__startTime

    def getStartTime(self):
        return self.__startTime

    def getEndTime(self):
        return self.__endTime

    def start(self):
        self.__startTime = time.time()

    def stop(self):
        self.__endTime = time.time()

    def getElapsedTime(self):
        return (self.__endTime - self.__startTime) * 1000


sw = StopWatch()
sw.start()

total = sum(range(1, 1_000_001))

sw.stop()

print(f"Sum from 1 to 1,000,000 = {total}")
print(f"Elapsed time: {sw.getElapsedTime():.2f} milliseconds")
