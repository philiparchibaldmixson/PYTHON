import math

points = [[-1, 0, 3], [-1, -1, -1], [4, 1, 1],
          [2, 0.5, 9], [3.5, 2, -1], [3, 1.5, 3], [-1.5, 4, 2],
          [5.5, 4, -0.5]]


def distance(p1, p2):
    return math.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2 + (p2[2] - p1[2])**2)


min_dist = float('inf')
p1_idx = p2_idx = 0

for i in range(len(points) - 1):
    for j in range(i + 1, len(points)):
        d = distance(points[i], points[j])
        if d < min_dist:
            min_dist = d
            p1_idx, p2_idx = i, j

print(f"The closest two points are {points[p1_idx]} and {points[p2_idx]}")
print(f"Their distance is {min_dist:.4f}")
