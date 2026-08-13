def equals(m1, m2):
    flat1 = sorted(v for row in m1 for v in row)
    flat2 = sorted(v for row in m2 for v in row)
    return flat1 == flat2


def readMatrix(name, rows, cols):
    values = list(map(int, input(f"Enter {name}: ").split()))
    return [values[r * cols:(r + 1) * cols] for r in range(rows)]


m1 = readMatrix("m1", 3, 3)
m2 = readMatrix("m2", 3, 3)

if equals(m1, m2):
    print("The two lists are identical")
else:
    print("The two lists are not identical")
