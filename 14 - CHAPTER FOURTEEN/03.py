import keyword
import tokenize

filename = input("Enter a Python source file: ").strip()
counts = {}

with open(filename, "r") as f:
    tokens = tokenize.generate_tokens(f.readline)
    for toktype, tokval, _, _, _ in tokens:
        if toktype == tokenize.NAME and tokval in keyword.kwlist:
            counts[tokval] = counts.get(tokval, 0) + 1

if not counts:
    print("No keywords found.")
else:
    print(f"{'Keyword':<15} {'Count'}")
    print("-" * 22)
    for kw in sorted(counts):
        print(f"{kw:<15} {counts[kw]}")
