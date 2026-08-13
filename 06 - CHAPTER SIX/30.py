import random

def rollDice():
    return random.randint(1, 6) + random.randint(1, 6)

def playOnce():
    total = rollDice()
    if total in (7, 11):
        return True
    elif total in (2, 3, 12):
        return False
    else:
        point = total
        while True:
            total = rollDice()
            if total == point:
                return True
            elif total == 7:
                return False


GAMES = 10000
wins = sum(1 for _ in range(GAMES) if playOnce())
print(f"Number of winning games: {wins} out of {GAMES}")
print(f"Winning percentage: {wins / GAMES * 100:.2f}%")
