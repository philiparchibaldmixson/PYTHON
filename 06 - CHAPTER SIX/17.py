import MyTriangle

sides = input("Enter three sides in double: ").split(",")
side1, side2, side3 = float(sides[0]), float(sides[1]), float(sides[2])

if MyTriangle.isValid(side1, side2, side3):
    print(f"The area of the triangle is {MyTriangle.area(side1, side2, side3)}")
else:
    print("Input is invalid")
