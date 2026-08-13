list1 = list(map(int, input("Enter ten numbers: ").split()))

list2 = []
for n in list1:
    if n not in list2:
        list2.append(n)

print("The distinct numbers are:", *list2)
