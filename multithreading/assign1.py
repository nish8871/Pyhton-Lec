class Person:
    def __init__(self,name,age=0,address=None):
        self.name=name
        self.age=age
        self.address=address

    def __str__(self):
        return f"{self.name} and {self.age} is : {self.address} "
    

p1=Person("alice")
p2=Person("bob",19)
p3=Person("abob",34,"delhi")


print(p1)
print(p2)
print(p3)