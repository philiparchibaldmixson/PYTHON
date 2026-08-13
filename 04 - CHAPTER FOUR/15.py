import random

# Generate a three-digit lottery number
lottery = random.randint(0, 999)
lotteryDigit1 = lottery // 100
lotteryDigit2 = (lottery % 100) // 10
lotteryDigit3 = lottery % 10

# Prompt user to enter a three-digit guess
guess = int(input("Enter your lottery pick (three digits): "))
guessDigit1 = guess // 100
guessDigit2 = (guess % 100) // 10
guessDigit3 = guess % 10

print("The lottery number is", lottery)

# Check exact match
if guess == lottery:
    print("Exact match: you win $10,000")
# Check all digits match (any order)
elif (
    (guessDigit1 == lotteryDigit1 or guessDigit1 == lotteryDigit2 or guessDigit1 == lotteryDigit3) and
    (guessDigit2 == lotteryDigit1 or guessDigit2 == lotteryDigit2 or guessDigit2 == lotteryDigit3) and
    (guessDigit3 == lotteryDigit1 or guessDigit3 == lotteryDigit2 or guessDigit3 == lotteryDigit3)
):
    print("Match all digits: you win $3,000")
# Check if any single digit matches
elif (
    guessDigit1 == lotteryDigit1 or guessDigit1 == lotteryDigit2 or guessDigit1 == lotteryDigit3 or
    guessDigit2 == lotteryDigit1 or guessDigit2 == lotteryDigit2 or guessDigit2 == lotteryDigit3 or
    guessDigit3 == lotteryDigit1 or guessDigit3 == lotteryDigit2 or guessDigit3 == lotteryDigit3
):
    print("Match one digit: you win $1,000")
else:
    print("Sorry, no match")
