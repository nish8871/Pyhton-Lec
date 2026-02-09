# age = int(input("Enter Your Age: "))

# if age>=18:
#     print("Cong!! You are eligible..")
# else:
#     print("Grow up dude....")

# if age<13:
#     print("abhi bacha h tu")
# elif age>13 and age<18:
#     print("jawani nikl rhi hai..")
# else:
#     print("Kingfisher lega ya magic moment")

# username=input("Enter your Username: ")
# password =input("Enter your password: ")

# if username=="admin" and password=="pass":
#     print("Welcome to Apna College ML/AI Course")
# elif username!="admin" and password=="pass":
#     print("Incorrect Username ")
# elif username=="admin" and password!="pass":
#     print("Incorrect password")
# else:
#     print("Invalid Credentails...")


# number=(input("enter the number "))


# if number.isdigit():  
#     number=int(number)
#     if number%2==0:
#         print("Even Number")
#     else:
#         print("Odd Number")

# else:
#     print("Please enter numerical value")


#NO SWITCH IN PYTHON , WE USE MATCH CASE INSTEAD:::


# col=input()

# match col:
#     case "red":
#         print("stop")
#     case "yellow":
#         print("go slow")
#     case "green":
#         print("go")
#     case _:
#         print("none traffic light color")


# num = input("Enter the number: ")

# if num.isdigit():
#     num=int(num)
#     i=1
#     while i<=10:
#         if i==5:
#             i+=1
#             continue
#         else:
#             print(num," * ",i," = ",num*i)
#         i+=1

# name="Nishanth is a boy"
# ans=0

# for i in name:
#     if i=='N':
#         ans+=1

# print(ans)


# num=1

# for i in range(num,10,2):
#     print(i)

str="abcdefgi"
# ans=0

# for i in str:
#     if i=='a' or i=='e' or i=='i' or i=='o' or i=='u':
#         ans+=1
# print(ans)

n=10

print((n*(n+1))/2)