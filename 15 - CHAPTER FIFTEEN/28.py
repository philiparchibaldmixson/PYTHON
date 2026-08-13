import os

def findWord(directory, word):
    for entry in os.listdir(directory):
        path = os.path.join(directory, entry)
        if os.path.isfile(path):
            try:
                with open(path, "r", encoding="utf-8", errors="ignore") as f:
                    for lineNum, line in enumerate(f, 1):
                        if word in line:
                            print(f"{path} (line {lineNum}): {line.rstrip()}")
            except Exception:
                pass
        elif os.path.isdir(path):
            findWord(path, word)

directory = input("Enter a directory: ")
word = input("Enter a word to search for: ")
findWord(directory, word)
