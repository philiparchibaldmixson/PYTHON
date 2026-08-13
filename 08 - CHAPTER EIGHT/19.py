class Rectangle2D:
    def __init__(self, x=0, y=0, width=0, height=0):
        self.__x = x
        self.__y = y
        self.__width = width
        self.__height = height

    def getX(self):
        return self.__x

    def setX(self, x):
        self.__x = x

    def getY(self):
        return self.__y

    def setY(self, y):
        self.__y = y

    def getWidth(self):
        return self.__width

    def setWidth(self, width):
        self.__width = width

    def getHeight(self):
        return self.__height

    def setHeight(self, height):
        self.__height = height

    def getArea(self):
        return self.__width * self.__height

    def getPerimeter(self):
        return 2 * (self.__width + self.__height)

    def containsPoint(self, x, y):
        return (abs(x - self.__x) <= self.__width / 2 and
                abs(y - self.__y) <= self.__height / 2)

    def contains(self, rect):
        return (self.__x - self.__width / 2 <= rect.__x - rect.__width / 2 and
                self.__x + self.__width / 2 >= rect.__x + rect.__width / 2 and
                self.__y - self.__height / 2 <= rect.__y - rect.__height / 2 and
                self.__y + self.__height / 2 >= rect.__y + rect.__height / 2)

    def overlaps(self, rect):
        return not (self.__x + self.__width / 2 < rect.__x - rect.__width / 2 or
                    rect.__x + rect.__width / 2 < self.__x - self.__width / 2 or
                    self.__y + self.__height / 2 < rect.__y - rect.__height / 2 or
                    rect.__y + rect.__height / 2 < self.__y - self.__height / 2)

    def __contains__(self, another):
        return another.contains(self)

    def __lt__(self, other):
        return self.getArea() < other.getArea()

    def __le__(self, other):
        return self.getArea() <= other.getArea()

    def __eq__(self, other):
        return self.getArea() == other.getArea()

    def __ne__(self, other):
        return self.getArea() != other.getArea()

    def __gt__(self, other):
        return self.getArea() > other.getArea()

    def __ge__(self, other):
        return self.getArea() >= other.getArea()


coords1 = input("Enter x1, y1, width1, height1: ").split(",")
coords2 = input("Enter x2, y2, width2, height2: ").split(",")

r1 = Rectangle2D(float(coords1[0]), float(coords1[1]), float(coords1[2]), float(coords1[3]))
r2 = Rectangle2D(float(coords2[0]), float(coords2[1]), float(coords2[2]), float(coords2[3]))

print(f"Area for r1 is {r1.getArea()}")
print(f"Perimeter for r1 is {r1.getPerimeter()}")
print(f"Area for r2 is {r2.getArea()}")
print(f"Perimeter for r2 is {r2.getPerimeter()}")
print(f"r1 contains the center of r2? {r1.containsPoint(r2.getX(), r2.getY())}")
print(f"r1 contains r2? {r1.contains(r2)}")
print(f"r1 overlaps r2? {r1.overlaps(r2)}")
