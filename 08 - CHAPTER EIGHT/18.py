import math


class Circle2D:
    def __init__(self, x=0, y=0, radius=0):
        self.__x = x
        self.__y = y
        self.__radius = radius

    def getX(self):
        return self.__x

    def setX(self, x):
        self.__x = x

    def getY(self):
        return self.__y

    def setY(self, y):
        self.__y = y

    def getRadius(self):
        return self.__radius

    def setRadius(self, radius):
        self.__radius = radius

    def getArea(self):
        return math.pi * self.__radius ** 2

    def getPerimeter(self):
        return 2 * math.pi * self.__radius

    def _distanceTo(self, circle2D):
        return math.sqrt((self.__x - circle2D.__x) ** 2 + (self.__y - circle2D.__y) ** 2)

    def containsPoint(self, x, y):
        return math.sqrt((self.__x - x) ** 2 + (self.__y - y) ** 2) < self.__radius

    def contains(self, circle2D):
        return self._distanceTo(circle2D) + circle2D.__radius <= self.__radius

    def overlaps(self, circle2D):
        return self._distanceTo(circle2D) < self.__radius + circle2D.__radius

    def __contains__(self, another):
        return another._distanceTo(self) + self.__radius <= another.__radius

    def __lt__(self, other):
        return self.__radius < other.__radius

    def __le__(self, other):
        return self.__radius <= other.__radius

    def __eq__(self, other):
        return self.__radius == other.__radius

    def __ne__(self, other):
        return self.__radius != other.__radius

    def __gt__(self, other):
        return self.__radius > other.__radius

    def __ge__(self, other):
        return self.__radius >= other.__radius


coords1 = input("Enter x1, y1, radius1: ").split(",")
coords2 = input("Enter x2, y2, radius2: ").split(",")

c1 = Circle2D(float(coords1[0]), float(coords1[1]), float(coords1[2]))
c2 = Circle2D(float(coords2[0]), float(coords2[1]), float(coords2[2]))

print(f"Area for c1 is {c1.getArea()}")
print(f"Perimeter for c1 is {c1.getPerimeter()}")
print(f"Area for c2 is {c2.getArea()}")
print(f"Perimeter for c2 is {c2.getPerimeter()}")
print(f"c1 contains the center of c2? {c1.containsPoint(c2.getX(), c2.getY())}")
print(f"c1 contains c2? {c1.contains(c2)}")
print(f"c1 overlaps c2? {c1.overlaps(c2)}")
