import math

coords = input("Enter a point with two coordinates: x and y: ").split()
x = float(coords[0])
y = float(coords[1])

distance = math.sqrt(x ** 2 + y ** 2)

if distance <= 10:
    print(f"Point ({x}, {y}) is in the circle")
else:
    print(f"Point ({x}, {y}) is not in the circle")
