numbers = list(map(int, input("Enter 10 integers: ").split()))

for i in range(len(numbers) - 1):
    for j in range(i + 1, len(numbers)):
        print(numbers[i], numbers[j])
