x1, y1, x2, y2 = map(float, input("Enter x1, y1, x2, y2: ").split())
x3, y3, x4, y4 = map(float, input("Enter x3, y3, x4, y4: ").split())

a = y1 - y2
b = -(x1 - x2)
e = (y1 - y2) * x1 - (x1 - x2) * y1

c = y3 - y4
d = -(x3 - x4)
f = (y3 - y4) * x3 - (x3 - x4) * y3

det = a * d - b * c

if det == 0:
    print("The two lines are parallel")
else:
    x = (e * d - b * f) / det
    y = (a * f - e * c) / det
    print(f"The intersecting point is ({x:.2f}, {y:.2f})")
