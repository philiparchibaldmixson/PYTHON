def m(i):
    if i == 1:
        return 1 / 2
    return m(i - 1) + i / (i + 1)

i = int(input("Enter an integer: "))
print(f"m({i}) = {m(i):.4f}")
