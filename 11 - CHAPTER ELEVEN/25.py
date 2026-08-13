def isMarkovMatrix(m):
    n = len(m)
    for row in m:
        if any(v <= 0 for v in row):
            return False
    for c in range(n):
        if abs(sum(m[r][c] for r in range(n)) - 1) > 1e-9:
            return False
    return True


print("Enter a 3-by-3 matrix row by row:")
matrix = [list(map(float, input().split())) for _ in range(3)]

if isMarkovMatrix(matrix):
    print("It is a Markov matrix")
else:
    print("It is not a Markov matrix")
