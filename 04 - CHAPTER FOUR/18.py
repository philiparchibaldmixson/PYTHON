rate = float(input("Enter the exchange rate from dollars to RMB: "))

direction = int(input("Enter 0 to convert dollars to RMB, 1 to convert RMB to dollars: "))

if direction == 0:
    dollars = float(input("Enter the dollar amount: "))
    rmb = dollars * rate
    print("${0:.2f} is {1:.2f} yuan".format(dollars, rmb))
elif direction == 1:
    rmb = float(input("Enter the RMB amount: "))
    dollars = rmb / rate
    print("{0:.2f} yuan is ${1:.2f}".format(rmb, dollars))
else:
    print("Incorrect input")
