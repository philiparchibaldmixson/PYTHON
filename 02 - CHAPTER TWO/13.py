integer = eval(input("Enter an integer: "))
four = integer % 10
three = (integer // 10) % 10
two = (integer // 100) % 10
one = (integer // 1000) % 10
print(one)
print(two)
print(three)
print(four)