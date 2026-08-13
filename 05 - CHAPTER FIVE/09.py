tuition = 10000
rate = 0.05

# Tuition after 10 years
for i in range(10):
    tuition *= (1 + rate)

print(f"Tuition in ten years: ${tuition:.2f}")

# Total cost for 4 years starting in year 10
total = 0
for i in range(4):
    total += tuition
    tuition *= (1 + rate)

print(f"Total cost of four years starting ten years from now: ${total:.2f}")
