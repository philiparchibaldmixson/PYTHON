def triangleArea(p1, p2, p3):
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3
    return abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)) / 2


def diagonalIntersection(v1, v3, v2, v4):
    """Returns the intersection of line v1-v3 and line v2-v4."""
    x1, y1 = v1; x2, y2 = v3
    x3, y3 = v2; x4, y4 = v4
    a1, b1 = y2 - y1, x1 - x2
    a2, b2 = y4 - y3, x3 - x4
    c1 = a1 * x1 + b1 * y1
    c2 = a2 * x3 + b2 * y3
    det = a1 * b2 - a2 * b1
    return [(c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det]


coords = list(map(float, input("Enter x1, y1, x2, y2, x3, y3, x4, y4: ").split()))
v = [[coords[i], coords[i + 1]] for i in range(0, 8, 2)]
v1, v2, v3, v4 = v

center = diagonalIntersection(v1, v3, v2, v4)

areas = sorted([
    triangleArea(v1, v2, center),
    triangleArea(v2, v3, center),
    triangleArea(v3, v4, center),
    triangleArea(v4, v1, center),
])

print("The areas are", " ".join(f"{a:.2f}" for a in areas))
