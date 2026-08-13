def reverse(lst):
    left, right = 0, len(lst) - 1
    while left < right:
        lst[left], lst[right] = lst[right], lst[left]
        left += 1
        right -= 1
    return lst

lst = list(map(float, input("Enter numbers: ").split()))
print("The reversed list is:", *reverse(lst))
