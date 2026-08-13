import math


class Rational:
    def __init__(self, numerator=0, denominator=1):
        if denominator == 0:
            raise RuntimeError("Denominator cannot be zero")
        gcd = math.gcd(abs(numerator), abs(denominator))
        sign = -1 if denominator < 0 else 1
        self.__numerator = sign * numerator // gcd
        self.__denominator = sign * denominator // gcd

    def getNumerator(self):
        return self.__numerator

    def getDenominator(self):
        return self.__denominator

    def __add__(self, other):
        n = self.__numerator * other.__denominator + other.__numerator * self.__denominator
        d = self.__denominator * other.__denominator
        return Rational(n, d)

    def __float__(self):
        return self.__numerator / self.__denominator

    def __str__(self):
        if self.__denominator == 1:
            return str(self.__numerator)
        return f"{self.__numerator}/{self.__denominator}"


try:
    r = Rational(1, 0)
except RuntimeError as ex:
    print(ex)

r = Rational(1, 2)
print(r)
