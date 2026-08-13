import random
import os

filename = input("Enter a filename: ")

if os.path.isfile(filename):
    print("The file already exists")
else:
    with open(filename, "w") as f:
        f.write(" ".join(str(random.randint(1, 100)) for _ in range(100)))

with open(filename, "r") as f:
    numbers = sorted(int(x) for x in f.read().split())

print(*numbers)
