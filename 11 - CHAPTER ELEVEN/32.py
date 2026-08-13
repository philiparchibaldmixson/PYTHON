def getTriangleArea(points):
    x1, y1 = points[0]
    x2, y2 = points[1]
    x3, y3 = points[2]
    area = abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)) / 2
    return None if area == 0 else area


coords = list(map(float, input("Enter x1, y1, x2, y2, x3, y3: ").split()))
points = [[coords[i], coords[i + 1]] for i in range(0, 6, 2)]

result = getTriangleArea(points)
if result is None:
    print("The three points are on the same line")
else:
    print(f"The area of the triangle is {result}")
