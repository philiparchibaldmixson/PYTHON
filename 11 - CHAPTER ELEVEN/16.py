def sort(points):
    return sorted(points, key=lambda p: p[1])


points = [[4, 34], [1, 7.5], [4, 8.5], [1, -4.5], [1, 4.5], [4, 6.6]]
print(sort(points))
