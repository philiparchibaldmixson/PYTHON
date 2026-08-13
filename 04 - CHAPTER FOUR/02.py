import random

number1 = random.randint(1, 100)
number2 = random.randint(1, 100)
number3 = random.randint(1, 100)

sum = int(print("Enter the sum of the three numbers:"))

if(sum == number1 + number2 + number3):
    print("Correct!")
else:
    print("Incorrect!")

