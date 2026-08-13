filename = input("Enter a filename: ")
target = input("Enter the string to be removed: ")

with open(filename, "r") as f:
    content = f.read()

with open(filename, "w") as f:
    f.write(content.replace(target, ""))

print("Done")
