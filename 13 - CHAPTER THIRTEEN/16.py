import random

salary_ranges = {
    "assistant": (50000, 80000),
    "associate": (60000, 110000),
    "full":      (75000, 130000),
}

with open("Salary.txt", "w") as f:
    for i in range(1, 1001):
        rank = random.choice(["assistant", "associate", "full"])
        lo, hi = salary_ranges[rank]
        salary = random.uniform(lo, hi)
        f.write(f"FirstName{i} LastName{i} {rank} {salary:.2f}\n")

print("Salary.txt created with 1000 records.")
