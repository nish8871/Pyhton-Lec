#lambda fun



a=lambda x:x*x


print(a(2))

# def li(func,l1):
#     l2=[]
#     for i in l1:
#         l2.append(func(i))

#     print(l2) 


# def  square(a):
#     return a*a


# li(square,[1,2,3])


# print(tuple(map(lambda x:x*x,[1,2,3])))

# print(list(filter(lambda x:x%2==0 , [2,3,4,5,6,7,8])))


from functools import reduce

print(reduce(lambda a,b:a+b,[1,2,3,4,5]))


l1="\n".join([f" 3 * {num} = {3*num}"  for num in range(1,31) if num%3==0])

print(l1)