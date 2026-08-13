import math

points = [[-1, 0, 3], [-1, -1, -1], [4, 1, 1],
          [2, 0.5, 9], [3.5, 2, -1], [3, 1.5, 3], [-1.5, 4, 2],
          [5.5, 4, -0.5]]


def distance(p1, p2):
    return math.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2 + (p2[2] - p1[2])**2)


min_dist = float('inf')
closest_pairs = []

for i in range(len(points) - 1):
    for j in range(i + 1, len(points)):
        d = distance(points[i], points[j])
        if d < min_dist:
            min_dist = d
            closest_pairs = [(i, j)]
        elif d == min_dist:
            closest_pairs.append((i, j))

print(f"Minimum distance: {min_dist:.4f}")
print("Closest pair(s):")
for i, j in closest_pairs:
    print(f"  {points[i]} and {points[j]}")
