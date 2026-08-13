import urllib.request
from collections import defaultdict

url = "http://cs.armstrong.edu/liang/data/Salary.txt"

with urllib.request.urlopen(url) as response:
    lines = response.read().decode("utf-8").splitlines()

totals = defaultdict(float)
counts = defaultdict(int)

for line in lines:
    parts = line.split()
    if len(parts) < 4:
        continue
    rank, salary = parts[2], float(parts[3])
    totals[rank] += salary
    counts[rank] += 1

ranks = ["assistant", "associate", "full"]

for rank in ranks:
    total = totals[rank]
    count = counts[rank]
    avg = total / count if count else 0
    print(f"{rank.capitalize()} professors: total = {total:,.2f}, average = {avg:,.2f}")

all_total = sum(totals.values())
all_count = sum(counts.values())
all_avg = all_total / all_count if all_count else 0
print(f"All faculty: total = {all_total:,.2f}, average = {all_avg:,.2f}")
