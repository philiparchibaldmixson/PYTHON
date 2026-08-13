# UML Diagram:
# -----------------------------------------
# Account
# -----------------------------------------
# - id: int
# - balance: float
# - annualInterestRate: float
# -----------------------------------------
# + Account(id=0, balance=100, annualInterestRate=0)
# + getId(): int
# + setId(id): None
# + getBalance(): float
# + setBalance(balance): None
# + getAnnualInterestRate(): float
# + setAnnualInterestRate(rate): None
# + getMonthlyInterestRate(): float
# + getMonthlyInterest(): float
# + withdraw(amount): None
# + deposit(amount): None
# -----------------------------------------

class Account:
    def __init__(self, id=0, balance=100, annualInterestRate=0):
        self.__id = id
        self.__balance = balance
        self.__annualInterestRate = annualInterestRate

    def getId(self):
        return self.__id

    def setId(self, id):
        self.__id = id

    def getBalance(self):
        return self.__balance

    def setBalance(self, balance):
        self.__balance = balance

    def getAnnualInterestRate(self):
        return self.__annualInterestRate

    def setAnnualInterestRate(self, rate):
        self.__annualInterestRate = rate

    def getMonthlyInterestRate(self):
        return self.__annualInterestRate / 100 / 12

    def getMonthlyInterest(self):
        return self.__balance * self.getMonthlyInterestRate()

    def withdraw(self, amount):
        self.__balance -= amount

    def deposit(self, amount):
        self.__balance += amount


account = Account(1122, 20000, 4.5)
account.withdraw(2500)
account.deposit(3000)

print(f"ID: {account.getId()}")
print(f"Balance: ${account.getBalance():,.2f}")
print(f"Monthly Interest Rate: {account.getMonthlyInterestRate() * 100:.4f}%")
print(f"Monthly Interest: ${account.getMonthlyInterest():,.2f}")
