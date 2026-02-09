class Product:

    _total_product=0

    def __init__(self,name,price):
        self.name=name
        self.price=price
        Product._total_product+=1

    @staticmethod
    def dicount(price,discount_percent):
        print(f" Discounted price is {price-price*discount_percent/100}")


    @classmethod
    def countofproduct(cls):
        print(f"total product is : {cls._total_product}")



p1=Product("laptop",40_000)

p1.dicount(40000,15)
Product.countofproduct()

p2=Product("ac",60000)

p3=Product("ac",60000)


p4=Product("ac",60000)


p5=Product("ac",60000)


p6=Product("ac",60000)


p7=Product("ac",60000)

p2.dicount(60000,8)
Product.countofproduct()

    

class sales(Product):
    def __init__(self,name,price):
        super().__init__(name,price)
        Product._total_product=Product._total_product-1
    @classmethod
    def comm(cls):
        commision=Product._total_product*20
        return commision
    

print(sales.comm())

s=sales('demo',0)

s.countofproduct()



##Duck typing
class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

def make_sound(obj):
    obj.sound()


make_sound(Dog())


li=[num for num in range(0,11) if num>5]

print(li)

# print(tuple(map(int,li)))

# print(tuple(map(str,input())))

print(tuple(filter(lambda x:x>4, [1,2,3,4,5,6])))


print(tuple(map(lambda x:x>4, [1,2,3,4,5,6])))


from functools import reduce

print(reduce(lambda a,b:a*b,[1,2,3,4,5]))