filename = input("Enter a filename: ")

with open(filename, "r") as f:
    content = f.read()

print(len(content), "characters")
print(len(content.split()), "words")
print(len(content.splitlines()), "lines")
