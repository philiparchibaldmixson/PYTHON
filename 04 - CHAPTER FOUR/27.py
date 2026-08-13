x, y = eval(input("Enter a point with x- and y-coordinates: "))

if x >= 0 and y >= 0 and x / 200 + y / 100 <= 1:
    print(f"The point ({x}, {y}) is in the triangle")
else:
    print(f"The point ({x}, {y}) is not in the triangle")
