import random

computer = random.randint(0, 2)
user = int(input("scissor (0), rock (1), paper (2): "))

# Display computer's pick
if computer == 0:
    print("The computer is scissor")
elif computer == 1:
    print("The computer is rock")
else:
    print("The computer is paper")

# Display user's pick
if user == 0:
    print("You are scissor")
elif user == 1:
    print("You are rock")
else:
    print("You are paper")

# Determine outcome
if user == computer:
    print("It is a draw")
elif (user == 0 and computer == 2) or \
     (user == 1 and computer == 0) or \
     (user == 2 and computer == 1):
    print("You won")
else:
    print("You lost")
