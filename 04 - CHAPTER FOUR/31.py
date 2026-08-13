x0, y0 = eval(input("Enter x0 and y0 for p0: "))
x1, y1 = eval(input("Enter x1 and y1 for p1: "))
x2, y2 = eval(input("Enter x2 and y2 for p2: "))

position = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)

if position > 0:
    print(f"p2 is on the left side of the line")
elif position == 0:
    print(f"p2 is on the line from p0 to p1")
else:
    print(f"p2 is on the right side of the line")
