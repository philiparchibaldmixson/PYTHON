scores = list(map(int, input("Enter scores: ").split()))

best = max(scores)

for i, score in enumerate(scores):
    if score >= best - 10:
        grade = "A"
    elif score >= best - 20:
        grade = "B"
    elif score >= best - 30:
        grade = "C"
    elif score >= best - 40:
        grade = "D"
    else:
        grade = "F"
    print(f"Student {i} score is {score} and grade is {grade}")
