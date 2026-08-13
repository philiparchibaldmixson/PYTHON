def selectionSort(lst):
    for i in range(len(lst) - 1, 0, -1):
        max_index = 0
        for j in range(1, i + 1):
            if lst[j] > lst[max_index]:
                max_index = j
        lst[i], lst[max_index] = lst[max_index], lst[i]

lst = list(map(int, input("Enter ten numbers: ").split()))
selectionSort(lst)
print("The sorted list is:", *lst)
