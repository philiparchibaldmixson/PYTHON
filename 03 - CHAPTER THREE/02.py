import math

point1 = eval(input("Enter latitude and longitude of point 1 (e.g., 39.55, -116.25): "))
point2 = eval(input("Enter latitude and longitude of point 2 (e.g., 39.55, -116.25): "))
d = 6371.01 * math.acos(math.sin(math.radians(point1[0])) * math.sin(math.radians(point2[0])) + math.cos(math.radians(point1[0])) * math.cos(math.radians(point2[0])) * math.cos(math.radians(point1[1] - point2[1])))
print("The distance between the two points is", d, "km")