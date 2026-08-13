import random

def shuffle(lst):
    for i in range(len(lst) - 1, 0, -1):
        j = random.randint(0, i)
        lst[i], lst[j] = lst[j], lst[i]
    return lst

lst = list(map(float, input("Enter numbers: ").split()))
print("The shuffled list is:", *shuffle(lst))
