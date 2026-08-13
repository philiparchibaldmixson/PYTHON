# UML Diagram:
# -----------------------------------------
# Fan
# -----------------------------------------
# SLOW = 1
# MEDIUM = 2
# FAST = 3
# - speed: int
# - on: bool
# - radius: float
# - color: str
# -----------------------------------------
# + Fan(speed=SLOW, radius=5, color="blue", on=False)
# + getSpeed(): int
# + setSpeed(speed): None
# + isOn(): bool
# + setOn(on): None
# + getRadius(): float
# + setRadius(radius): None
# + getColor(): str
# + setColor(color): None
# -----------------------------------------

class Fan:
    SLOW   = 1
    MEDIUM = 2
    FAST   = 3

    def __init__(self, speed=1, radius=5, color="blue", on=False):
        self.__speed  = speed
        self.__on     = on
        self.__radius = radius
        self.__color  = color

    def getSpeed(self):
        return self.__speed

    def setSpeed(self, speed):
        self.__speed = speed

    def isOn(self):
        return self.__on

    def setOn(self, on):
        self.__on = on

    def getRadius(self):
        return self.__radius

    def setRadius(self, radius):
        self.__radius = radius

    def getColor(self):
        return self.__color

    def setColor(self, color):
        self.__color = color


fan1 = Fan(Fan.FAST, 10, "yellow", True)
fan2 = Fan(Fan.MEDIUM, 5, "blue", False)

for i, fan in enumerate([fan1, fan2], 1):
    print(f"Fan {i}:")
    print(f"  Speed:  {fan.getSpeed()}")
    print(f"  Radius: {fan.getRadius()}")
    print(f"  Color:  {fan.getColor()}")
    print(f"  On:     {fan.isOn()}")
    print()
