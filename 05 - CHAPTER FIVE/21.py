n = 8

# width of the widest (bottom) row after stripping leading spaces
bottom = ""
for j in range(n):
    bottom += f"{2 ** j:4d}"
for j in range(n - 2, -1, -1):
    bottom += f"{2 ** j:4d}"
max_width = len(bottom.lstrip())

for i in range(n):
    row = ""
    for j in range(i + 1):          # ascending: 2^0 to 2^i
        row += f"{2 ** j:4d}"
    for j in range(i - 1, -1, -1):  # descending: 2^(i-1) to 2^0
        row += f"{2 ** j:4d}"
    row = row.lstrip()
    padding = (max_width - len(row)) // 2
    print(" " * padding + row)
