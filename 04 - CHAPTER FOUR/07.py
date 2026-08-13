# Receive the amount
amount = int(input("Enter an amount in cents, for example, 1156: "))

# Convert the amount to cents
remainingAmount = amount

# Find the number of one dollars
numberOfOneDollars = remainingAmount // 100
remainingAmount = remainingAmount % 100

# Find the number of quarters in the remaining amount
numberOfQuarters = remainingAmount // 25
remainingAmount = remainingAmount % 25

# Find the number of dimes in the remaining amount
numberOfDimes = remainingAmount // 10
remainingAmount = remainingAmount % 10

# Find the number of nickels in the remaining amount
numberOfNickels = remainingAmount // 5
remainingAmount = remainingAmount % 5

# Find the number of pennies in the remaining amount
numberOfPennies = remainingAmount

# Display the results
print("Your amount", amount, "consists of")

if numberOfOneDollars != 0:
    if numberOfOneDollars == 1:
        print("\t", numberOfOneDollars, "dollar")
    else:
        print("\t", numberOfOneDollars, "dollars")

if numberOfQuarters != 0:
    if numberOfQuarters == 1:
        print("\t", numberOfQuarters, "quarter")
    else:
        print("\t", numberOfQuarters, "quarters")

if numberOfDimes != 0:
    if numberOfDimes == 1:
        print("\t", numberOfDimes, "dime")
    else:
        print("\t", numberOfDimes, "dimes")

if numberOfNickels != 0:
    if numberOfNickels == 1:
        print("\t", numberOfNickels, "nickel")
    else:
        print("\t", numberOfNickels, "nickels")

if numberOfPennies != 0:
    if numberOfPennies == 1:
        print("\t", numberOfPennies, "penny")
    else:
        print("\t", numberOfPennies, "pennies")
