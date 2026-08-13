class LinearEquation:
    def __init__(self, a, b, c, d, e, f):
        self.__a = a
        self.__b = b
        self.__c = c
        self.__d = d
        self.__e = e
        self.__f = f

    def isSolvable(self):
        return (self.__a * self.__d - self.__b * self.__c) != 0

    def getX(self):
        return (self.__e * self.__d - self.__b * self.__f) / (self.__a * self.__d - self.__b * self.__c)

    def getY(self):
        return (self.__a * self.__f - self.__e * self.__c) / (self.__a * self.__d - self.__b * self.__c)


x1, y1 = map(float, input("Enter x1, y1 for point 1 of line 1: ").split())
x2, y2 = map(float, input("Enter x2, y2 for point 2 of line 1: ").split())
x3, y3 = map(float, input("Enter x3, y3 for point 1 of line 2: ").split())
x4, y4 = map(float, input("Enter x4, y4 for point 2 of line 2: ").split())

# Line 1: (y2-y1)x - (x2-x1)y = (y2-y1)x1 - (x2-x1)y1
a = y2 - y1
b = -(x2 - x1)
e = a * x1 + b * y1

# Line 2: (y4-y3)x - (x4-x3)y = (y4-y3)x3 - (x4-x3)y3
c = y4 - y3
d = -(x4 - x3)
f = c * x3 + d * y3

eq = LinearEquation(a, b, c, d, e, f)

if eq.isSolvable():
    print(f"The intersecting point is ({eq.getX():.2f}, {eq.getY():.2f})")
else:
    print("The two lines are parallel and do not intersect.")
