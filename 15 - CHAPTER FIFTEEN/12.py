def largest(lst):
    if len(lst) == 1:
        return lst[0]
    return max(lst[0], largest(lst[1:]))

numbers = input("Enter integers separated by spaces: ").split()
lst = [int(x) for x in numbers]
print(f"The largest number is {largest(lst)}")
