import random

number1 = random.randint(1, 100)
number2 = random.randint(1, 100)

sum = int(input("Enter the sum of the two numbers: "))

if(sum == number1 + number2):
    print(True)
else:
    print(False)