import random

num_balls = int(input("Enter the number of balls to drop: "))
num_slots = int(input("Enter the number of slots in the bean machine: "))

slots = [0] * num_slots
rows = num_slots - 1  # number of nail rows = slots - 1

for _ in range(num_balls):
    path = ""
    pos = 0
    for _ in range(rows):
        move = random.randint(0, 1)
        path += "R" if move else "L"
        pos += move
    print(path)
    slots[pos] += 1

print()
max_count = max(slots)
for row in range(max_count, 0, -1):
    for count in slots:
        print("O" if count >= row else " ", end=" ")
    print()
