import math

def area(n, side):
    return (n * side ** 2) / (4 * math.tan(math.pi / n))


n    = int(input("Enter the number of sides: "))
side = float(input("Enter the side: "))
print(f"The area of the polygon is {area(n, side):.2f}")
