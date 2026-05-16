class mobile:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price
    
    def display_info(self):  # Renamed to avoid conflict
        print(f"This mobile is {self.brand}")
        print(f"It has a price of {self.price}")

samsung = mobile("samsung", 30000)
samsung.display_info()