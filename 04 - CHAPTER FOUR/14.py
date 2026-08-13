import random

number1 = random.randint(0, 1)

guess = int(input("Guess the coin toss! Enter 0 for heads or 1 for tails: "))

if guess == number1 and guess == 0:
    print("You guessed it right! It was heads.")
elif guess == number1 and guess == 1:
    print("You guessed it right! It was tails.")
else:
    print("Sorry, wrong guess. The correct answer was", "heads" if number1 == 0 else "tails")