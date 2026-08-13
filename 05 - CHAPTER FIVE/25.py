n = 50000

# Left to right: 1 + 1/2 + 1/3 + ... + 1/n
result_left = 0.0
for i in range(1, n + 1):
    result_left += 1 / i

# Right to left: 1/n + ... + 1/3 + 1/2 + 1
result_right = 0.0
for i in range(n, 0, -1):
    result_right += 1 / i

print(f"Left  to right: {result_left:.15f}")
print(f"Right to left:  {result_right:.15f}")
