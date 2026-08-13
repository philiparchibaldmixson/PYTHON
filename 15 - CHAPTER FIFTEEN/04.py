def m(i):
    if i == 1:
        return 1
    return m(i - 1) + 1 / i

for i in range(1, 11):
    print(f"m({i}) = {m(i):.4f}")
