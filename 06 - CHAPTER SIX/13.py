def m(i):
    return sum(k / (k + 1) for k in range(1, i + 1))


print(f"{'i':<17} {'m(i)'}")
print("-" * 28)
for i in range(1, 21):
    print(f"{i:<17} {m(i):.4f}")
