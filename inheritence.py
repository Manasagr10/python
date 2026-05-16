class vehicle:
    def start(self):
        print("vehicle is starting")
class bike(vehicle):
    def __init__ (self,name):
        self.name=name
    def ride(self):
        print("bike is ridng")
b=bike("be")
b.start()
b.ride()