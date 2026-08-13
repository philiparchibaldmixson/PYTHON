import random

TRIALS = 10000


def simulate(size):
    dead_ends = 0
    start = size // 2 - 1

    for _ in range(TRIALS):
        x, y = start, start
        visited = {(x, y)}

        while True:
            neighbors = [(x + dx, y + dy)
                         for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))
                         if 0 <= x + dx < size and 0 <= y + dy < size
                         and (x + dx, y + dy) not in visited]
            if not neighbors:
                dead_ends += 1
                break
            x, y = random.choice(neighbors)
            visited.add((x, y))
            if x == 0 or x == size - 1 or y == 0 or y == size - 1:
                break  # reached boundary

    return dead_ends / TRIALS * 100


for size in range(10, 81):
    prob = simulate(size)
    print(f"For a lattice of size {size}, the probability of dead-end paths is {prob:.1f}%")
