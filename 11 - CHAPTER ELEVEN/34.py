def getRightmostLowestPoint(points):
    # lowest y first, then rightmost x as tiebreaker
    return min(points, key=lambda p: (p[1], -p[0]))


coords = list(map(float, input("Enter 6 points: ").split()))
points = [[coords[i], coords[i + 1]] for i in range(0, len(coords), 2)]

p = getRightmostLowestPoint(points)
print(f"The rightmost lowest point is ({p[0]}, {p[1]})")
