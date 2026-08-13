weight1, price1 = eval(input("Enter weight and price separated by a comma: "))
weight2, price2 = eval(input("Enter weight and price separated by a comma: "))

unitPrice1 = price1 / weight1
unitPrice2 = price2 / weight2

if unitPrice1 < unitPrice2:
    print("The first product has a better price.")
elif unitPrice1 > unitPrice2:
    print("The second product has a better price.")
else:
    print("Both products have the same price.")