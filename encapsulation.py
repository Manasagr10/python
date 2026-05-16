class BankAccount:
    def __init__(self,account_number,balance):
        self.__account_number=account_number
        self.__balance=balance
    def deposit(self,amount):
        self.__balance += amount
        print(f"deposited{amount}.new balance {self.__balance}")
    def withdraw(self,amount):
        if amount<=self.__balance:
            self.__balance -= amount
            print(f"withdrawn {amount}.new balance {self.__balance}")
BA=BankAccount(767676,2000)
BA.deposit(1000)
BA.withdraw(500)