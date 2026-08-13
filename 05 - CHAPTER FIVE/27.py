for limit in range(10000, 100001, 10000):
    total = 0.0
    for i in range(1, limit + 1):
        total += ((-1) ** (i + 1)) / (2 * i - 1)
    pi = 4 * total
    print(f"i = {limit:<10} pi = {pi:.10f}")
