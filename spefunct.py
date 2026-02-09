
a2=lambda a: 'eligible' if a>=18 else 'not'
print(a2(18))


# def list1(l1,func):
#     l2=[]
#     for i in l1:
#         l2.append(func(i))
#     return l2

print(list(map(lambda a:a*a,(1,2,3))))

print(tuple(map(lambda a:a*a,(1,2,3))))

print(tuple(map(int,[2,3,4,5,6])))

# res = list1([1,2,3],lambda x:x*x)

#print(res)


# print(list(map(lambda x:x>10,[1,2,34,0,92,2,5])))


# print(list(filter(lambda x:x>10,[1,2,34,0,92,2,5])))


# print(tuple(filter(lambda a:a*a,(1,2,3))))

# print(tuple(filter(int,[2,3,4,5,6])))



# print(tuple(map(lambda a,b:a+b,[2],[2,3,4])))


from functools import reduce

print(reduce(lambda a,b:a+b,[1,2,3,4,])) 


