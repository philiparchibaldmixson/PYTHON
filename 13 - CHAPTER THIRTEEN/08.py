input_file = input("Enter an input filename: ")
output_file = input("Enter an output filename: ")

with open(input_file, "rb") as f:
    data = f.read()

with open(output_file, "wb") as f:
    f.write(bytes((b + 5) % 256 for b in data))

print("Done")
