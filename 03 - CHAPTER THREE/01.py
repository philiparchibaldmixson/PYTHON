import math

centerToAVertex = eval(input("Enter the distance from the center to a vertex: "))
sideLength = 2 * centerToAVertex * math.sin(math.pi / 5)
area = 3 * math.sqrt(3) / 2 * sideLength ** 2
print("The area of the pentagon is", area)