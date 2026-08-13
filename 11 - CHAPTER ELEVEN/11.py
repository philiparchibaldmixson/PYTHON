n = int(input("Enter a number between 0 and 511: "))

bits = format(n, '09b')  # 9-bit binary string, zero-padded

for row in range(3):
    print(" ".join("H" if bits[row * 3 + col] == "0" else "T" for col in range(3)))
