from abc import ABC, abstractmethod

class employee(ABC):
    @abstractmethod
    def calc_salary(self):
        pass

class manager(employee):
    def calc_salary(self):
        print("manager's salary is calclated")