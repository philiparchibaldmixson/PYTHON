import math


class Point:
    def __init__(self, x=0, y=0):
        self.__x = x
        self.__y = y

    def getX(self):
        return self.__x

    def getY(self):
        return self.__y

    def distance(self, other):
        return math.sqrt((self.__x - other.__x) ** 2 + (self.__y - other.__y) ** 2)

    def isNearBy(self, p1):
        return self.distance(p1) < 5

    def __str__(self):
        return f"({self.__x}, {self.__y})"


coords = input("Enter two points x1, y1, x2, y2: ").split(",")
x1, y1, x2, y2 = float(coords[0]), float(coords[1]), float(coords[2]), float(coords[3])

p1 = Point(x1, y1)
p2 = Point(x2, y2)

dist = p1.distance(p2)
print(f"The distance between the two points is {dist:.2f}")

if p1.isNearBy(p2):
    print("The two points are near each other")
else:
    print("The two points are not near each other")
