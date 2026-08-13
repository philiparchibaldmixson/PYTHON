import math

def solveQuadratic(eqn, roots):
    a, b, c = eqn
    discriminant = b * b - 4 * a * c
    if discriminant > 0:
        roots.append((-b + math.sqrt(discriminant)) / (2 * a))
        roots.append((-b - math.sqrt(discriminant)) / (2 * a))
        return 2
    elif discriminant == 0:
        roots.append(-b / (2 * a))
        return 1
    else:
        return 0

a, b, c = map(float, input("Enter a, b, c: ").split())
roots = []
num_roots = solveQuadratic([a, b, c], roots)

if num_roots == 0:
    print("The equation has no real roots")
elif num_roots == 1:
    print(f"The equation has one root: {roots[0]:.4f}")
else:
    print(f"The equation has two roots: {roots[0]:.4f} and {roots[1]:.4f}")
