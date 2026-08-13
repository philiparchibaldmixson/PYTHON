def bubbleSort(lst):
    for i in range(len(lst) - 1, 0, -1):
        for j in range(i):
            if lst[j] > lst[j + 1]:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]

lst = list(map(int, input("Enter ten numbers: ").split()))
bubbleSort(lst)
print("The sorted list is:", *lst)
