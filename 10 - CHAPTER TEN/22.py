import random

SUITS = ["Spades", "Clubs", "Hearts", "Diamonds"]
RANKS = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]

collected = {}  # suit -> first card name picked for that suit
picks = 0

while len(collected) < 4:
    rank = random.choice(RANKS)
    suit = random.choice(SUITS)
    picks += 1
    if suit not in collected:
        collected[suit] = f"{rank} of {suit}"

for suit in SUITS:
    print(collected[suit])

print(f"Number of picks: {picks}")
