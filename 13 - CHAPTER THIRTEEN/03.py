filename = input("Enter a filename: ")

with open(filename, "r") as f:
    scores = [float(x) for x in f.read().split()]

total = sum(scores)
print(f"There are {len(scores)} scores")
print(f"The total is {total:.0f}")
print(f"The average is {total / len(scores):.2f}")
