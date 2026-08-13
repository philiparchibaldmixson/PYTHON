a, b, c, d, e, f = eval(input("Enter six values separated by commas: "))

if a*d - b*c == 0:
    print("The equation has no solution.")
else:
    x = (e*d - b*f) / (a*d - b*c)
    y = (a*f - e*c) / (a*d - b*c)
    print(f"The solution is x = {x}, y = {y}")
