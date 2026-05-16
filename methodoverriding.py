class shape:
    def draw(self):
        print("drawing shape")

class circle(shape):
    def draw(self):
        super().draw()
        print("drawing circle")