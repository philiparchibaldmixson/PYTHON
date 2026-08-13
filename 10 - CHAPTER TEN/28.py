def partition(lst):
    pivot = lst[0]
    low, high = 1, len(lst) - 1

    while low <= high:
        while low <= high and lst[low] <= pivot:
            low += 1
        while low <= high and lst[high] > pivot:
            high -= 1
        if low < high:
            lst[low], lst[high] = lst[high], lst[low]
            low += 1
            high -= 1

    lst[0], lst[high] = lst[high], lst[0]
    return high

lst = list(map(int, input("Enter a list: ").split()))
pivot_index = partition(lst)
print(f"After the partition, the list is", *lst)
print(f"The pivot is at index {pivot_index}")
