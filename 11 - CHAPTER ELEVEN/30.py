def linearEquation(a, b):
    det = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    if det == 0:
        return None
    x = (b[0] * a[1][1] - b[1] * a[0][1]) / det
    y = (b[1] * a[0][0] - b[0] * a[1][0]) / det
    return [x, y]


values = list(map(float, input("Enter a00, a01, a10, a11, b0, b1: ").split(",")))
a = [[values[0], values[1]], [values[2], values[3]]]
b = [values[4], values[5]]

result = linearEquation(a, b)
if result is None:
    print("The equation has no solution")
else:
    print(f"x is {result[0]} and y is {result[1]}")
