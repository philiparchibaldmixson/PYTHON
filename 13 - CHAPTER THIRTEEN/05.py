filename = input("Enter a filename: ")
old = input("Enter the old string to be replaced: ")
new = input("Enter the new string to replace the old string: ")

with open(filename, "r") as f:
    content = f.read()

with open(filename, "w") as f:
    f.write(content.replace(old, new))

print("Done")
