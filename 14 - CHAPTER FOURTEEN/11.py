VOWELS = {'a', 'e', 'i', 'o', 'u'}

filename = input("Enter a text filename: ").strip()

vowels = 0
consonants = 0

with open(filename, "r") as f:
    for ch in f.read().lower():
        if ch in VOWELS:
            vowels += 1
        elif ch.isalpha():
            consonants += 1

print(f"Number of vowels:     {vowels}")
print(f"Number of consonants: {consonants}")
