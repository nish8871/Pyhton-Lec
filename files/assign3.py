from abc import ABC,abstractmethod

class Employye(ABC):
    @abstractmethod
    def cal_salary():
        pass


class Intern(Employye):

    def cal_salary(self):
        return "10000"
    
class FTE(Employye):
    def cal_salary(self):
        return "35000"
    
class Contract(Employye):

    def cal_salary(self):
        return "22000"
    


i1=Intern()

f=FTE()
     
c=Contract()
print(i1.cal_salary())
print(f.cal_salary())
print(c.cal_salary())