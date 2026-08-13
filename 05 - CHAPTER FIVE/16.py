n1 = int(input("Enter first integer:50 "))
n2 = int(input("Enter second integer: "))

d = min(n1, n2)
while n1 % d != 0 or n2 % d != 0:
    d -= 1

print(f"The greatest common divisor of {n1} and {n2} is {d}")
