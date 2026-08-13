positive = 0
negative = 0
total = 0
average = 0
flag = 1

while flag != 0:
    number = int(input("Enter an integer, the input ends if it is 0: "))
    if number > 0:
        positive += 1
    elif number < 0:
        negative += 1
    total += number

    if number == 0:
        flag = 0

if positive + negative > 0:
    average = total / (positive + negative)

print(f"Positive numbers: {positive}")
print(f"Negative numbers: {negative}")
print(f"Total: {total}")
print(f"Average: {average}")