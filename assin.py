# salary = int(input())

# if salary<30000:
#     print("Payable tax amount: ",salary*0.05) 
# elif salary>30000 and salary<70000:
#     print("Payable tax amount: ",salary*0.15)
# else:
#     print("Payable tax amount: ",salary*0.25)


# num1 = 10
# num2= 20

# def print_even(a,b):
#     for i in range(a,b+1,2):
#         print(i)

# print_even(num1,num2)

# num=31221
# sum=0
# count=0
# while(num>0):
#     t = num%10
   
#     count+=1
#     sum=sum+t
#     num=num//10


# print(sum)


# for n in range(1,101):
#     if n%3==0 and n%5==0:
#         print(n)



# num= int(input())
# istrue=True

# while(istrue):
#     if num>=0:
#         print("positive")
#     else:
#         print("negative")

#     print("do you want to continue")
#     ans=input()
#     if(ans=="yes"):
#         num= int(input())
#         istrue=True
#     else:
#         istrue=False
#         print("Progarm ended")


# def cal(a,b,op):
#     if op == '+':
#         print(a+b)
#     elif op == '-':
#         print(a-b)
#     elif op == '*':
#         print(a*b)
#     elif op == "/":
#         print(a//b)


# cal(2,3,'+')
# cal(2,3,'-')
# cal(2,3,'*')
# cal(3,3,'/')

'''secretnum=10
count=0
input1=int(input())
while input1!=secretnum:
    if(input1>secretnum):
        print("too high")
        input1=int(input())
        count+=1
    elif(input1<secretnum):
        print("too low")
        input1=int(input())
        count+=1
print("The secert number is ",input1  ,"!!!! you own , in ",count ," try")'''



# li= [f"3 * {num} = num*{num}"  for num in range(1,31) if num%3==0]
# print(li)

li = [f"3 * {num} = {3*num}" for num in range(1, 11) ]
print("\n".join(li))


print(list(map(lambda x: x*x*x,[1,2,3,4,5])))

print(list(filter(lambda x:x>=5,[1,2,3,4,5,6,7,8,9,10])))

from functools import reduce

print(reduce(lambda a,b:a+b, [1,2,3,4,5,6]))

