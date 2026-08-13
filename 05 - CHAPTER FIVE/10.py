import os

script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "score.txt")

with open(file_path, "r") as file:
    number_of_students = int(file.readline())
    highest = float("-inf")
    for _ in range(number_of_students):
        score = int(file.readline())
        if score > highest:
            highest = score

print(f"The highest score is {highest}")
