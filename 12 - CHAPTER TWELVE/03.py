class Account:
    def __init__(self, id=0, balance=100, annualInterestRate=0):
        self.__id = id
        self.__balance = balance
        self.__annualInterestRate = annualInterestRate

    def getId(self):
        return self.__id

    def getBalance(self):
        return self.__balance

    def withdraw(self, amount):
        self.__balance -= amount

    def deposit(self, amount):
        self.__balance += amount


accounts = [Account(i, 100) for i in range(10)]

while True:
    try:
        id = int(input("Enter an account id: "))
        if id < 0 or id > 9:
            raise ValueError
    except ValueError:
        print("Please enter a correct id (0-9)")
        continue

    account = accounts[id]

    while True:
        print("\nMain menu")
        print("1: check balance")
        print("2: withdraw")
        print("3: deposit")
        print("4: exit")
        choice = input("Enter a choice: ").strip()

        if choice == "1":
            print(f"The balance is {account.getBalance():.2f}")
        elif choice == "2":
            amount = float(input("Enter an amount to withdraw: "))
            account.withdraw(amount)
        elif choice == "3":
            amount = float(input("Enter an amount to deposit: "))
            account.deposit(amount)
        elif choice == "4":
            break
        else:
            print("Invalid choice, please try again")
