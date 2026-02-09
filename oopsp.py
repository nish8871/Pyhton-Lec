# class Demo:
#     def __init__(self, a=None, b=None):
#         self.a = a
#         self.b = b
#     def show(self):
#         print(self.a," ",self.b)
# d1 = Demo(10)
# d2 = Demo(10, 20)
# d3=Demo()
# d1.show()
# d2.show()
# d3.show()


# class Animal:
#     def sound(self):
#         print("Some sound")

# class Dog(Animal):
#     # def sound(self):                # overriding
#     #     print("Bark")
#     pass
# d = Dog()
# d.sound()

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def area(self):
        print("Area of circle")

c = Circle()
c.area()
