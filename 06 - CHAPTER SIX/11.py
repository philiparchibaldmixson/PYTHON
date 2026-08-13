def computeCommission(salesAmount):
    if salesAmount <= 5000:
        return salesAmount * 0.08
    elif salesAmount <= 10000:
        return 5000 * 0.08 + (salesAmount - 5000) * 0.10
    else:
        return 5000 * 0.08 + 5000 * 0.10 + (salesAmount - 10000) * 0.12


print(f"{'Sales Amount':<21} {'Commission'}")
print("-" * 35)
for amount in range(10000, 100001, 5000):
    print(f"{amount:<21} {computeCommission(amount)}")
