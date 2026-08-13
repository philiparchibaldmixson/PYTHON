# UML Diagram:
# -----------------------------------------
# LinearEquation
# -----------------------------------------
# - a: float
# - b: float
# - c: float
# - d: float
# - e: float
# - f: float
# -----------------------------------------
# + LinearEquation(a, b, c, d, e, f)
# + getA(): float
# + getB(): float
# + getC(): float
# + getD(): float
# + getE(): float
# + getF(): float
# + isSolvable(): bool
# + getX(): float
# + getY(): float
# -----------------------------------------

class LinearEquation:
    def __init__(self, a, b, c, d, e, f):
        self.__a = a
        self.__b = b
        self.__c = c
        self.__d = d
        self.__e = e
        self.__f = f

    def getA(self): return self.__a
    def getB(self): return self.__b
    def getC(self): return self.__c
    def getD(self): return self.__d
    def getE(self): return self.__e
    def getF(self): return self.__f

    def isSolvable(self):
        return (self.__a * self.__d - self.__b * self.__c) != 0

    def getX(self):
        return (self.__e * self.__d - self.__b * self.__f) / (self.__a * self.__d - self.__b * self.__c)

    def getY(self):
        return (self.__a * self.__f - self.__e * self.__c) / (self.__a * self.__d - self.__b * self.__c)


a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))
d = float(input("Enter d: "))
e = float(input("Enter e: "))
f = float(input("Enter f: "))

eq = LinearEquation(a, b, c, d, e, f)

if eq.isSolvable():
    print(f"x = {eq.getX():.2f}  y = {eq.getY():.2f}")
else:
    print("The equation has no solution.")
