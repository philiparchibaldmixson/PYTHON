number_of_students = int(input("Enter the number of students: "))

highest = float("-inf")
second_highest = float("-inf")

for i in range(number_of_students):
    score = int(input(f"Enter score for student {i + 1}: "))
    if score > highest:
        second_highest = highest
        highest = score
    elif score > second_highest:
        second_highest = score

print(f"The highest score is {highest}")
print(f"The second highest score is {second_highest}")
