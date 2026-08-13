def sameLine(points):
    x0, y0 = points[0]
    x1, y1 = points[1]
    for i in range(2, len(points)):
        xi, yi = points[i]
        # cross product of vectors (p1-p0) and (pi-p0); zero means collinear
        if (y1 - y0) * (xi - x0) != (yi - y0) * (x1 - x0):
            return False
    return True


coords = list(map(float, input("Enter five points: ").split()))
points = [[coords[i], coords[i + 1]] for i in range(0, len(coords), 2)]

if sameLine(points):
    print("The five points are on the same line")
else:
    print("The five points are not on the same line")
