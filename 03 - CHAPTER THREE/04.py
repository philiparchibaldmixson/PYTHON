import math

length = eval(input("Enter the length of the side: "))
area = (5 * length ** 2) / (4 * math.tan(math.pi / 5))
print("The area of the pentagon is", area)