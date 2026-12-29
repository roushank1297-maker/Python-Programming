from abc import ABCMeta, abstractmethod

class shape(metaclass = ABCMeta):
    @abstractmethod
    def printarea(self):
        return 0
    
class Rectangle(shape):
    type = "Rectangle"
    sides = 4
    def __init__(self):
        self.length = 6
        self.breadth = 7

    # def printarea(self):
    #     return self.length * self.breadth

rec1 = Rectangle()