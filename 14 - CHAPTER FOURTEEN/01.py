import keyword
import tokenize

def countKeywords(filename):
    keywords = keyword.kwlist
    count = 0
    found = []

    with open(filename, "r") as f:
        tokens = tokenize.generate_tokens(f.readline)
        for toktype, tokval, _, _, _ in tokens:
            if toktype == tokenize.NAME and tokval in keywords:
                count += 1
                found.append(tokval)

    return count, found

filename = input("Enter a Python source file: ").strip()
count, found = countKeywords(filename)

print("The keywords in", filename, "are:")
for kw in found:
    print(kw)
print("The number of keywords in", filename, "is", count)
