def m(i):
    if i == 1:
        return 1 / 3
    return m(i - 1) + i / (2 * i + 1)

for i in range(1, 11):
    print(f"m({i}) = {m(i):.4f}")
