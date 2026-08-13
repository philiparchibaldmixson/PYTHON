def m(i):
    return 4 * sum((-1) ** k / (2 * k + 1) for k in range(i))


print(f"{'i':<17} {'m(i)'}")
print("-" * 28)
for i in range(1, 1001, 100):
    print(f"{i:<17} {m(i):.4f}")
