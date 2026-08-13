numbers = list(map(int, input("Enter integers: ").split()))

print("The reversed list is:", *numbers[::-1])
