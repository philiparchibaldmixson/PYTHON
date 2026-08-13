def indexOfSmallestElement(lst):
    min_index = 0
    for i in range(1, len(lst)):
        if lst[i] < lst[min_index]:
            min_index = i
    return min_index

lst = list(map(float, input("Enter numbers: ").split()))
print(f"The index of the smallest element is {indexOfSmallestElement(lst)}")
