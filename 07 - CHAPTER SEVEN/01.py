# UML Diagram:
# ---------------------------------
# Rectangle
# ---------------------------------
# - width: float
# - height: float
# ---------------------------------
# + Rectangle(width=1, height=2)
# + getArea(): float
# + getPerimeter(): float
# ---------------------------------

class Rectangle:
    def __init__(self, width=1, height=2):
        self.width = width
        self.height = height

    def getArea(self):
        return self.width * self.height

    def getPerimeter(self):
        return 2 * (self.width + self.height)


r1 = Rectangle(4, 40)
r2 = Rectangle(3.5, 35.7)

for r in [r1, r2]:
    print(f"Width: {r.width}")
    print(f"Height: {r.height}")
    print(f"Area: {r.getArea()}")
    print(f"Perimeter: {r.getPerimeter()}")
    print()
