def format(number, width):
    s = str(number)
    return s.zfill(width) if width > len(s) else s


number = int(input("Enter an integer: "))
width = int(input("Enter the width: "))
print("The formatted number is", format(number, width))
