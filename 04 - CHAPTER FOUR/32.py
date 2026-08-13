x0, y0 = eval(input("Enter x0 and y0 for p0: "))
x1, y1 = eval(input("Enter x1 and y1 for p1: "))
x2, y2 = eval(input("Enter x2 and y2 for p2: "))

# Cross product: 0 means p2 is on the infinite line through p0 and p1
cross = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)

# p2 must also lie within the bounding box of the segment
on_segment = (cross == 0 and
              min(x0, x1) <= x2 <= max(x0, x1) and
              min(y0, y1) <= y2 <= max(y0, y1))

if on_segment:
    print(f"({x2}, {y2}) is on the line segment from ({x0}, {y0}) to ({x1}, {y1})")
else:
    print(f"({x2}, {y2}) is not on the line segment from ({x0}, {y0}) to ({x1}, {y1})")
