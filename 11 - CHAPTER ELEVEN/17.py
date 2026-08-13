n, limit = input().split()
n, limit = int(n), float(limit)

balances = [0.0] * n
loans = [[0.0] * n for _ in range(n)]  # loans[i][j] = amount bank i lent to bank j

for i in range(n):
    data = list(map(float, input().split()))
    balances[i] = data[0]
    num_borrowers = int(data[1])
    for k in range(num_borrowers):
        borrower = int(data[2 + k * 2])
        amount = data[3 + k * 2]
        loans[i][borrower] = amount

unsafe = [False] * n
unsafe_order = []
changed = True

while changed:
    changed = False
    for i in range(n):
        if not unsafe[i] and balances[i] + sum(loans[i]) < limit:
            unsafe[i] = True
            unsafe_order.append(i)
            changed = True
            # lenders can no longer count loans made to this now-unsafe bank
            for j in range(n):
                loans[j][i] = 0.0

if unsafe_order:
    print("Unsafe banks are", " ".join(map(str, unsafe_order)))
else:
    print("No unsafe banks")
