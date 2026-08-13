import math

n = 10
print("Enter ten numbers: ")

total = 0.0
totalSquared = 0.0

for i in range(n):
    x = float(input())
    total += x
    totalSquared += x * x

mean = total / n
deviation = math.sqrt((totalSquared - total * total / n) / (n - 1))

print(f"The mean is {mean:.2f}")
print(f"The standard deviation is {deviation:.5f}")
