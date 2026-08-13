import random

# Generate a two-digit lottery number with distinct digits
lotteryDigit1 = random.randint(0, 9)
lotteryDigit2 = random.randint(0, 9)
while lotteryDigit2 == lotteryDigit1:
    lotteryDigit2 = random.randint(0, 9)

lottery = lotteryDigit1 * 10 + lotteryDigit2

# Prompt user to enter a two-digit guess
guess = int(input("Enter your lottery pick (two digits): "))
guessDigit1 = guess // 10
guessDigit2 = guess % 10

print("The lottery number is", lottery)

# Check exact match
if guess == lottery:
    print("Exact match: you win $10,000")
# Check both digits match in any order
elif guessDigit1 == lotteryDigit2 and guessDigit2 == lotteryDigit1:
    print("Match all digits: you win $3,000")
# Check if any single digit matches
elif (guessDigit1 == lotteryDigit1 or guessDigit1 == lotteryDigit2 or
      guessDigit2 == lotteryDigit1 or guessDigit2 == lotteryDigit2):
    print("Match one digit: you win $1,000")
else:
    print("Sorry, no match")
