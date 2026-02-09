s1="nishant"



print(s1)


s1="i love my india "

print(s1[:])
print(s1[::-1])

print(s1[-1:10:-1])

a=10
b=5
print("sum of {} and {} is {}".format(a,b,a+b))

print("sum of {0} and {1} is {2}".format(a,b,a+b))

print("sum of {a} and {b} is ".format(a=5,b=10))

print(f"sum of {a} and {b} is {a+b}")

l1=[]

l1.extend([1,2])
l1.append([2,3])
l1[2]=120
print(l1)
print(l1.pop())
print(l1)



s11={1,2,3}
print(s11)
print(s11.remove(3))
print(s11)
print(s11.discard(5))
