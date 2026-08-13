scores = list(map(float, input("Enter scores: ").split()))

average = sum(scores) / len(scores)

above = sum(1 for s in scores if s >= average)
below = len(scores) - above

print(f"Average is {average:.1f}")
print(f"Number of scores above or equal to the average: {above}")
print(f"Number of scores below the average: {below}")
