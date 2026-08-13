n = int(input("Enter the number of lines: "))

num_width = len(str(n))
separator = "  "

max_row_width = (2 * n - 1) * num_width + (2 * n - 2) * len(separator)

for i in range(1, n + 1):
    numbers = list(range(i, 0, -1)) + list(range(2, i + 1))
    row = separator.join(f"{num:{num_width}d}" for num in numbers)
    padding = (max_row_width - len(row)) // 2
    print(" " * padding + row)

