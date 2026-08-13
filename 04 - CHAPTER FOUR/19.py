a = float(input("Enter the first edge: "))
b = float(input("Enter the second edge: "))
c = float(input("Enter the third edge: "))

if a + b > c and a + c > b and b + c > a:
    print("The perimeter is", a + b + c)
else:
    print("The input is invalid")
