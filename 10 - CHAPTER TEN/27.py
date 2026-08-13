def isConsecutiveFour(values):
    for i in range(len(values) - 3):
        if values[i] == values[i+1] == values[i+2] == values[i+3]:
            return True
    return False

values = list(map(int, input("Enter a series of integers: ").split()))
if isConsecutiveFour(values):
    print("The list has four consecutive numbers with the same value")
else:
    print("The list has no four consecutive numbers with the same value")
