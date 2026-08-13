# UML Diagram:
# -----------------------------------------
# RegularPolygon
# -----------------------------------------
# - n: int
# - side: float
# - x: float
# - y: float
# -----------------------------------------
# + RegularPolygon(n=3, side=1, x=0, y=0)
# + getN(): int
# + setN(n): None
# + getSide(): float
# + setSide(side): None
# + getX(): float
# + setX(x): None
# + getY(): float
# + setY(y): None
# + getPerimeter(): float
# + getArea(): float
# -----------------------------------------

import math

class RegularPolygon:
    def __init__(self, n=3, side=1, x=0, y=0):
        self.__n    = n
        self.__side = side
        self.__x    = x
        self.__y    = y

    def getN(self):
        return self.__n

    def setN(self, n):
        self.__n = n

    def getSide(self):
        return self.__side

    def setSide(self, side):
        self.__side = side

    def getX(self):
        return self.__x

    def setX(self, x):
        self.__x = x

    def getY(self):
        return self.__y

    def setY(self, y):
        self.__y = y

    def getPerimeter(self):
        return self.__n * self.__side

    def getArea(self):
        return (self.__n * self.__side ** 2) / (4 * math.tan(math.pi / self.__n))


p1 = RegularPolygon()
p2 = RegularPolygon(6, 4)
p3 = RegularPolygon(10, 4, 5.6, 7.8)

for i, p in enumerate([p1, p2, p3], 1):
    print(f"Polygon {i} (n={p.getN()}, side={p.getSide()}, x={p.getX()}, y={p.getY()}):")
    print(f"  Perimeter: {p.getPerimeter():.2f}")
    print(f"  Area:      {p.getArea():.2f}")
    print()
