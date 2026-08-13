import random

number1 = random.randint(0, 99)
number2 = random.randint(0, 99)

answer = int(input("What is " + str(number1) + " * " + str(number2) + "? "))

if answer == number1 * number2:
    print("You got it right!")
else:
    print("Your answer is wrong.")
    print(number1, "*", number2, "should be", number1 * number2)
