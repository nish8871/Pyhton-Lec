# class father:
#     def act(self):
#         print("acting father")

# class child(father):
#     def act(self):           #override
#         print('nepo kid')


# obj=child()
# obj.act()


# a=3+4  #operator overload
# c='a'+'b'

# print(a)
# print(c)

# #overload
# def sumbetter(a,b,c=0):
#     if c==0:
#         return sum(a,b)
#     else:
#         return sum1(a,b,c)
    
# def sum(a,b):
#     print(a+b)

# def sum1(a,b,c):
#     print(a+b+c)

# obj1=sumbetter(1,2)
# obj2=sumbetter(1,2,3)
    


from abc import ABC,abstractmethod


class login(ABC):

    @abstractmethod
    def loging(self):
        pass

    @abstractmethod
    def auth(self):
        pass

class Buyer(login):

    @abstractmethod
    def loging(self):
        pass

    def auth(self):
        print("otp send")

class buyerf(Buyer):

    def loging(self):
        print("success")

b=buyerf()
b.loging()