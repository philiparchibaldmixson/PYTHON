# UML Diagram:
# -----------------------------------------
# QuadraticEquation
# -----------------------------------------
# - a: float
# - b: float
# - c: float
# -----------------------------------------
# + QuadraticEquation(a, b, c)
# + getA(): float
# + getB(): float
# + getC(): float
# + getDiscriminant(): float
# + getRoot1(): float
# + getRoot2(): float
# -----------------------------------------

import math

class QuadraticEquation:
    def __init__(self, a, b, c):
        self.__a = a
        self.__b = b
        self.__c = c

    def getA(self):
        return self.__a

    def getB(self):
        return self.__b

    def getC(self):
        return self.__c

    def getDiscriminant(self):
        return self.__b ** 2 - 4 * self.__a * self.__c

    def getRoot1(self):
        if self.getDiscriminant() < 0:
            return 0
        return (-self.__b + math.sqrt(self.getDiscriminant())) / (2 * self.__a)

    def getRoot2(self):
        if self.getDiscriminant() < 0:
            return 0
        return (-self.__b - math.sqrt(self.getDiscriminant())) / (2 * self.__a)


a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

eq = QuadraticEquation(a, b, c)
discriminant = eq.getDiscriminant()

if discriminant > 0:
    print(f"The equation has two roots: {eq.getRoot1():.6f} and {eq.getRoot2():.6f}")
elif discriminant == 0:
    print(f"The equation has one root: {eq.getRoot1():.6f}")
else:
    print("The equation has no roots.")
