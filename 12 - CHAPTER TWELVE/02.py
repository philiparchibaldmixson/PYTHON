class Location:
    def __init__(self, row, column, maxValue):
        self.row = row
        self.column = column
        self.maxValue = maxValue


def locateLargest(a):
    loc = Location(0, 0, a[0][0])
    for i in range(len(a)):
        for j in range(len(a[i])):
            if a[i][j] > loc.maxValue:
                loc = Location(i, j, a[i][j])
    return loc


def main():
    rows, cols = map(int, input("Enter the number of rows and columns in the list: ").split())
    a = []
    for i in range(rows):
        row = list(map(float, input(f"Enter row {i}: ").split()))
        a.append(row)

    loc = locateLargest(a)
    print(f"The location of the largest element is {loc.maxValue} at ({loc.row}, {loc.column})")


main()
