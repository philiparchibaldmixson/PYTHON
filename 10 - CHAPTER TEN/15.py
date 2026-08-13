def isSorted(lst):
    for i in range(len(lst) - 1):
        if lst[i] > lst[i + 1]:
            return False
    return True

lst = list(map(int, input("Enter list: ").split()))
if isSorted(lst):
    print("The list is already sorted")
else:
    print("The list is not sorted")
