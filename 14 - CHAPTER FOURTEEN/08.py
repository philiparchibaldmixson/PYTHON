filename = input("Enter a text file: ").strip()

with open(filename, "r") as f:
    words = f.read().split()

# Strip punctuation and normalize to lowercase
cleaned = set()
for word in words:
    w = word.strip(".,!?;:\"'()[]{}-").lower()
    if w:
        cleaned.add(w)

for word in sorted(cleaned):
    print(word)
