# t=(1,2,3)

# print(t[1])

# print(type(t))
# from collections import namedtuple

# Student = namedtuple("a", ["name", "age", "marks"])
# s = Student("Nishanth", 20, 95)

# print(s)


# e = Student(1, "Nishu",90)

# print(e)


# from collections import deque

# l=['s','t','a','r','t']
# q=deque(l)

# q.popleft()

# print(q)



# while True:
#     n=input()
#     if n.lower()=="quit":
#         break 
#     else:
#         print("give a num:")
#         n=input()
#     if int(n)>0 and int(n)<=100:
#         if int(n)>0:
#             print("positive")
            
#         else:
#             print("negative")
            



# info={}

# while(True):
#     n=input('''
#         A:ADD
#         B:UPDATE        
#         C:SEARCH
#         D:DISPLAY
#         0:EXIT
#     '''
#     )
#     match(n.upper()):
#         case 'A':
#             info[input("enter name: ")]=int(input("enter val: "))
#         case 'B':
#             info[input("enter name: ")]=int(input("enter val: "))
#         case 'C':
#             key=input("enter name to search : ")
#             if key in info:
#                 print(info[key])
#             else:
#                 print("no key found")
#         case 'D':
#             print(info)
#         case '0':
#             break
#         case _ :
#             print("wrong val")

    

words =["apple","banana","kiwi","cherry","mango"]

word={}
