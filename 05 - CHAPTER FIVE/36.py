import random

NAMES = ["scissor", "rock", "paper"]

userWins = 0
computerWins = 0

while userWins <= 2 and computerWins <= 2:
    computer = random.randint(0, 2)
    user = int(input("scissor (0), rock (1), paper (2): "))

    print(f"The computer is {NAMES[computer]}")
    print(f"You are {NAMES[user]}")

    if user == computer:
        print("It is a draw\n")
    elif (user == 0 and computer == 2) or \
         (user == 1 and computer == 0) or \
         (user == 2 and computer == 1):
        userWins += 1
        print(f"You won (user {userWins}, computer {computerWins})\n")
    else:
        computerWins += 1
        print(f"You lost (user {userWins}, computer {computerWins})\n")

if userWins > 2:
    print("You are the overall winner!")
else:
    print("The computer is the overall winner!")
