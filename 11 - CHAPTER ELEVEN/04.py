hours = [
    [2, 4, 3, 4, 5, 8, 8],
    [7, 3, 4, 3, 3, 4, 4],
    [3, 3, 4, 3, 3, 2, 2],
    [9, 3, 4, 7, 3, 4, 1],
    [3, 5, 4, 3, 6, 3, 8],
    [3, 4, 4, 6, 3, 4, 4],
    [3, 7, 4, 8, 3, 8, 4],
    [6, 3, 5, 9, 2, 7, 9],
]

totals = [[i, sum(hours[i])] for i in range(len(hours))]
totals.sort(key=lambda x: x[1], reverse=True)

print(f"{'Employee':<12} {'Total Hours'}")
for emp, total in totals:
    print(f"Employee {emp:<3}  {total}")
