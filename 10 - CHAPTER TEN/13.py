def eliminateDuplicates(lst):
    result = []
    for n in lst:
        if n not in result:
            result.append(n)
    return result

lst = list(map(int, input("Enter ten numbers: ").split()))
print("The distinct numbers are:", *eliminateDuplicates(lst))
