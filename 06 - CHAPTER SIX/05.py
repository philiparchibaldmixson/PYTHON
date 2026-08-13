def displaySortedNumbers(num1, num2, num3):
    sorted_nums = sorted([num1, num2, num3])
    print(f"The sorted numbers are {sorted_nums[0]} {sorted_nums[1]} {sorted_nums[2]}")


numbers = input("Enter three numbers: ").split()
num1, num2, num3 = float(numbers[0]), float(numbers[1]), float(numbers[2])
displaySortedNumbers(num1, num2, num3)
