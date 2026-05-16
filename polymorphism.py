class shape:
    def calc_area(self):
        print("area calclated")

class circle(shape):
    def __init__(self,radius):
        self.radius=radius

    def calc_area(self):
        print(f"area of circle: {(22/7)*self.radius*self.radius}")

class rectangle(shape):
    def __init__(self,l,b):
        self.l=l
        self.b=b

    def calc_area(self):
        print(f"area of rectangle: {(22/7)*self.l*self.b}")

c=circle(5)
r=rectangle(3,2)

c.calc_area()
r.calc_area()