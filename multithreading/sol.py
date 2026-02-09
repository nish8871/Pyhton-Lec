l1=[num for num in range(1,11)]

t1=tuple(num for num in range(1,11))

s=({num for num in range(1,11)})

print(l1)
print(t1)
print(s)

name=['nish','tarun','anil']
marks=[70,70,90]      
d=({key:val for (key,val)  in zip(name,marks)})


print(d)