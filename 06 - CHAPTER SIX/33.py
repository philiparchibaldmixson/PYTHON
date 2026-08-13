import math

def area(s):
    return (5 * s ** 2) / (4 * math.tan(math.pi / 5))


s = float(input("Enter the side of a pentagon: "))
print(f"The area of the pentagon is {area(s):.2f}")
