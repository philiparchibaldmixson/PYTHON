import random

ranks = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]
suits = ["Clubs", "Diamonds", "Hearts", "Spades"]

card = random.randint(0, 51)
rank = ranks[card % 13]
suit = suits[card // 13]

print(f"The card you picked is {rank} of {suit}")
