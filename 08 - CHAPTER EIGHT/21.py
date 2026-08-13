import math


class Complex:
    def __init__(self, a=0, b=0):
        self.__a = a
        self.__b = b

    def getRealPart(self):
        return self.__a

    def getImaginaryPart(self):
        return self.__b

    def __add__(self, other):
        return Complex(self.__a + other.__a, self.__b + other.__b)

    def __sub__(self, other):
        return Complex(self.__a - other.__a, self.__b - other.__b)

    def __mul__(self, other):
        a, b, c, d = self.__a, self.__b, other.__a, other.__b
        return Complex(a * c - b * d, b * c + a * d)

    def __truediv__(self, other):
        a, b, c, d = self.__a, self.__b, other.__a, other.__b
        denom = c ** 2 + d ** 2
        return Complex((a * c + b * d) / denom, (b * c - a * d) / denom)

    def __abs__(self):
        return math.sqrt(self.__a ** 2 + self.__b ** 2)

    def __str__(self):
        if self.__b == 0:
            return str(self.__a)
        sign = "+" if self.__b >= 0 else "-"
        return f"({self.__a} {sign} {abs(self.__b)}i)"


def parseComplex(s):
    parts = s.split(",")
    return Complex(float(parts[0]), float(parts[1]))


c1 = parseComplex(input("Enter the first complex number: "))
c2 = parseComplex(input("Enter the second complex number: "))

print(f"{c1} + {c2} = {c1 + c2}")
print(f"{c1} - {c2} = {c1 - c2}")
print(f"{c1} * {c2} = {c1 * c2}")
print(f"{c1} / {c2} = {c1 / c2}")
print(f"|{c1}| = {abs(c1)}")
