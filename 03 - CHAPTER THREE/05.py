import math

numberOfSides = eval(input("Enter the number of sides: "))
length = eval(input("Enter the length of the side: "))
area = (numberOfSides * length ** 2) / (4 * math.tan(math.pi / numberOfSides))
print("The area of the polygon is", area)