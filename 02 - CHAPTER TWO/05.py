subtotal, gratuityRate = eval(input("Enter the subtotal and gratuity rate: "))
tax = subtotal * (gratuityRate / 100)
total = subtotal + tax
print(f"The gratuity is {tax} and the total is {total}")