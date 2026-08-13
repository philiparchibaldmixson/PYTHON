import random

words = ["program", "python", "hangman", "keyboard", "science",
         "terminal", "function", "variable", "algorithm", "database"]

def play(word):
    guessed = ["*"] * len(word)
    missed = 0
    correct_letters = set()

    while "*" in guessed:
        display = "".join(guessed)
        letter = input(f"(Guess) Enter a letter in word {display} > ").lower()

        if letter in correct_letters:
            print(f"{letter} is already in the word")
        elif letter in word:
            correct_letters.add(letter)
            for i, ch in enumerate(word):
                if ch == letter:
                    guessed[i] = letter
        else:
            print(f"{letter} is not in the word")
            missed += 1

    print(f"The word is {word}. You missed {missed} time{'s' if missed != 1 else ''}")

while True:
    play(random.choice(words))
    again = input("Do you want to guess another word? Enter y or n> ").lower()
    if again != "y":
        break
