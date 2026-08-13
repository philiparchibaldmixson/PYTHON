def equals(m1, m2):
    return all(m1[r][c] == m2[r][c]
               for r in range(len(m1))
               for c in range(len(m1[r])))


def readMatrix(name, rows, cols):
    values = list(map(int, input(f"Enter {name}: ").split()))
    return [values[r * cols:(r + 1) * cols] for r in range(rows)]


m1 = readMatrix("m1", 3, 3)
m2 = readMatrix("m2", 3, 3)

if equals(m1, m2):
    print("The two lists are strictly identical")
else:
    print("The two lists are not strictly identical")
