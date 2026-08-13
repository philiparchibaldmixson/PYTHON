coords = input("Enter a point with two coordinates: x and y: ").split()
x = float(coords[0])
y = float(coords[1])

if abs(x) <= 10 / 2 and abs(y) <= 5 / 2:
    print(f"Point ({x}, {y}) is in the rectangle")
else:
    print(f"Point ({x}, {y}) is not in the rectangle")
