import math

def distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


x1, y1 = eval(input("Enter x1 and y1: "))
x2, y2 = eval(input("Enter x2 and y2: "))

print(f"The distance between ({x1}, {y1}) and ({x2}, {y2}) is {distance(x1, y1, x2, y2)}")
