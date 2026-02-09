class Student:
    city="pune"   #static property/attribute/data 
    def __init__(self,name,rollNo,percentage) -> None:
        
        self.rollNo=rollNo
        self.name =name
        self.percentage=percentage

    # def study():
    #     print(name," is playing")
    # def play():
    #     pass
print(Student.city)
s1=Student('nishanth',101,90)
print(s1.city)
print(s1.name,s1.percentage,s1.rollNo)
