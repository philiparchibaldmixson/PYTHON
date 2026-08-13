for limit in range(10000, 100001, 10000):
    e = 1.0
    item = 1.0
    for i in range(1, limit + 1):
        item /= i
        e += item
    print(f"i = {limit:<10} e = {e:.15f}")
