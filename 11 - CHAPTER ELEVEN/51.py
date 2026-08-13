data = input("Enter students' names and scores: ").split()
students = [[int(data[i + 1]), data[i]] for i in range(0, len(data), 2)]
students.sort()
for score, name in students:
    print(name, score)
