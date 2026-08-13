GOAL = 30000
BASE_SALARY = 5000

sales = 0.0

while True:
    if sales <= 5000:
        commission = sales * 0.08
    elif sales <= 10000:
        commission = 5000 * 0.08 + (sales - 5000) * 0.10
    else:
        commission = 5000 * 0.08 + 5000 * 0.10 + (sales - 10000) * 0.12

    if BASE_SALARY + commission >= GOAL:
        break

    sales += 1

print(f"The minimum sales needed to earn ${GOAL:,} is ${sales:,.2f}")
