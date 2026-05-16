class employee:
    def __init__(self,name,designation,salary=30000):
        self.name=name
        self.designation=designation
        self.salary=salary
    def display(self):
        print("name:",self.name)
        print("designation:",self.designation)
        print("salary:",self.salary)
d=employee("karan","HR",31000)
l=employee("rahul","MANAGER")
print(l.salary)