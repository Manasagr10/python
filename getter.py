class bankAccount:
    def __init__(self,balance):
        self.__balance=balance

    def get_balance(self):
        return self.__balance
    
    def set_balance(self,updated_balance):
        if updated_balance <0:
            print("error: balance can't be negative")
            return
        self.__balance=updated_balance

b=bankAccount(1000)
b.set_balance(100)