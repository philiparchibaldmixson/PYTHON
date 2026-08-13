keys = ['A', 'B', 'A', 'C', 'C', 'D', 'E', 'E', 'A', 'D']

answers = [
    ['A', 'B', 'A', 'C', 'C', 'D', 'E', 'E', 'A', 'D'],
    ['D', 'B', 'A', 'B', 'C', 'A', 'E', 'E', 'A', 'D'],
    ['E', 'D', 'D', 'A', 'C', 'B', 'E', 'E', 'A', 'D'],
    ['C', 'B', 'A', 'E', 'D', 'C', 'E', 'E', 'A', 'D'],
    ['A', 'B', 'D', 'C', 'C', 'D', 'E', 'E', 'A', 'D'],
    ['B', 'B', 'E', 'C', 'C', 'D', 'E', 'E', 'A', 'D'],
    ['B', 'B', 'A', 'C', 'C', 'D', 'E', 'E', 'A', 'D'],
    ['E', 'B', 'E', 'C', 'C', 'D', 'E', 'E', 'A', 'D'],
]

def countCorrect(studentAnswers):
    return sum(1 for i in range(len(keys)) if studentAnswers[i] == keys[i])

scores = [[i, countCorrect(answers[i])] for i in range(len(answers))]
scores.sort(key=lambda x: x[1])

print(f"{'Student':<10} {'Correct'}")
for student, correct in scores:
    print(f"{student:<10} {correct}")
