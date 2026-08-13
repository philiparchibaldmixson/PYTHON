def count(s):
    counts = [0] * 10
    for ch in s:
        if ch.isdigit():
            counts[int(ch)] += 1
    return counts

s = input("Enter a string: ")
counts = count(s)

for i in range(10):
    if counts[i] == 1:
        print(f"{i} occurs 1 time")
    elif counts[i] > 1:
        print(f"{i} occurs {counts[i]} times")
