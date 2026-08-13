import math


class TriangleError(RuntimeError):
    def __init__(self, side1, side2, side3):
        super().__init__("Invalid triangle: sides cannot form a triangle")
        self.__side1 = side1
        self.__side2 = side2
        self.__side3 = side3

    def getSide1(self):
        return self.__side1

    def getSide2(self):
        return self.__side2

    def getSide3(self):
        return self.__side3


class GeometricObject:
    def __init__(self, color="white", filled=False):
        self.__color = color
        self.__filled = filled

    def getColor(self):
        return self.__color

    def setColor(self, color):
        self.__color = color

    def isFilled(self):
        return self.__filled

    def setFilled(self, filled):
        self.__filled = filled

    def __str__(self):
        return f"color: {self.__color} and filled: {self.__filled}"


class Triangle(GeometricObject):
    def __init__(self, side1=1.0, side2=1.0, side3=1.0):
        super().__init__()
        if (side1 + side2 <= side3 or
                side1 + side3 <= side2 or
                side2 + side3 <= side1):
            raise TriangleError(side1, side2, side3)
        self.__side1 = side1
        self.__side2 = side2
        self.__side3 = side3

    def getSide1(self):
        return self.__side1

    def getSide2(self):
        return self.__side2

    def getSide3(self):
        return self.__side3

    def getArea(self):
        s = (self.__side1 + self.__side2 + self.__side3) / 2
        return math.sqrt(s * (s - self.__side1) * (s - self.__side2) * (s - self.__side3))

    def getPerimeter(self):
        return self.__side1 + self.__side2 + self.__side3

    def __str__(self):
        return (f"Triangle: side1 = {self.__side1} side2 = {self.__side2} "
                f"side3 = {self.__side3}")


def main():
    side1 = float(input("Enter side 1: "))
    side2 = float(input("Enter side 2: "))
    side3 = float(input("Enter side 3: "))
    color = input("Enter color: ")
    filled = input("Is it filled? (1 for yes, 0 for no): ") == "1"

    try:
        triangle = Triangle(side1, side2, side3)
        triangle.setColor(color)
        triangle.setFilled(filled)
        print(triangle)
        print(f"Area: {triangle.getArea():.2f}")
        print(f"Perimeter: {triangle.getPerimeter():.2f}")
        print(f"Color: {triangle.getColor()}")
        print(f"Filled: {triangle.isFilled()}")
    except TriangleError as ex:
        print(ex)
        print(f"Sides were: {ex.getSide1()}, {ex.getSide2()}, {ex.getSide3()}")


main()
