# Return true if point (x2, y2) is on the left side of the
# directed line from (x0, y0) to (x1, y1)
def leftOfTheLine(x0, y0, x1, y1, x2, y2):
    return (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0) > 0

# Return true if point (x2, y2) is on the same line from (x0, y0) to (x1, y1)
def onTheSameLine(x0, y0, x1, y1, x2, y2):
    return (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0) == 0

# Return true if point (x2, y2) is on the line segment from (x0, y0) to (x1, y1)
def onTheLineSegment(x0, y0, x1, y1, x2, y2):
    return (onTheSameLine(x0, y0, x1, y1, x2, y2) and
            min(x0, x1) <= x2 <= max(x0, x1) and
            min(y0, y1) <= y2 <= max(y0, y1))


coords = input("Enter x0, y0, x1, y1, x2, y2: ").split(",")
x0, y0, x1, y1, x2, y2 = (float(c) for c in coords)

if onTheLineSegment(x0, y0, x1, y1, x2, y2):
    print(f"({x2}, {y2}) is on the line segment from ({x0}, {y0}) to ({x1}, {y1})")
elif onTheSameLine(x0, y0, x1, y1, x2, y2):
    print(f"({x2}, {y2}) is on the same line from ({x0}, {y0}) to ({x1}, {y1})")
elif leftOfTheLine(x0, y0, x1, y1, x2, y2):
    print(f"({x2}, {y2}) is on the left side of the line from ({x0}, {y0}) to ({x1}, {y1})")
else:
    print(f"({x2}, {y2}) is on the right side of the line from ({x0}, {y0}) to ({x1}, {y1})")
